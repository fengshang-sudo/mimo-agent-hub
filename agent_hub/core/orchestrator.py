"""调度器 - 负责 Agent 注册、任务分发和结果聚合"""
from __future__ import annotations
import json
import os
from typing import Any
from agent_hub.core.agent import Agent
from agent_hub.core.task import TaskDecomposer, SubTask
from agent_hub.core.memory import ConversationMemory

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None


class Orchestrator:
    """多 Agent 调度器，协调多个 Agent 完成复杂任务。"""

    def __init__(
        self,
        api_key: str | None = None,
        base_url: str = "https://api.xiaomimimo.com/v1",
        model: str = "mimo-v2.5-pro",
        max_rounds: int = 10,
    ):
        self.api_key = api_key or os.getenv("MIMO_API_KEY", "")
        self.base_url = base_url
        self.model = model
        self.max_rounds = max_rounds
        self._agents: dict[str, Agent] = {}
        self.decomposer = TaskDecomposer(self._build_client(), model)
        self.memory = ConversationMemory(window_size=50)

    def _build_client(self):
        if OpenAI is None:
            return None
        return OpenAI(api_key=self.api_key, base_url=self.base_url)

    def register_agent(self, agent: Agent) -> None:
        """注册一个 Agent。"""
        self._agents[agent.name] = agent

    def get_agent(self, name: str) -> Agent | None:
        return self._agents.get(name)

    def list_agents(self) -> list[dict]:
        return [
            {"name": a.name, "role": a.role, "status": a.status.value}
            for a in self._agents.values()
        ]

    def run(self, task: str, auto_decompose: bool = True) -> str:
        """执行任务。自动分解为子任务并分发给合适的 Agent。"""
        self.memory.add("user", task)

        if not auto_decompose or len(self._agents) <= 1:
            return self._run_single(task)

        subtasks = self.decomposer.decompose(task, list(self._agents.values()))
        results = []

        for st in subtasks:
            agent = self._agents.get(st.agent_name)
            if agent is None:
                agent = self._pick_best_agent(st)
            if agent is None:
                results.append(f"[跳过] 无可用 Agent 处理: {st.description}")
                continue

            context = {"task": task, "prev_results": results}
            result = agent.execute(st.action, st.description, context)
            results.append(result)
            self.memory.add("assistant", result, agent=agent.name)

        final = self._synthesize(task, results)
        self.memory.add("assistant", final)
        return final

    def _run_single(self, task: str) -> str:
        """单 Agent 模式执行。"""
        agents = list(self._agents.values())
        if not agents:
            return "错误: 未注册任何 Agent"
        agent = agents[0]
        result = agent.execute("respond", task, {"task": task})
        self.memory.add("assistant", result, agent=agent.name)
        return result

    def _pick_best_agent(self, subtask: SubTask) -> Agent | None:
        """根据子任务描述选择最合适的 Agent。"""
        for agent in self._agents.values():
            if agent.status.value == "idle":
                return agent
        return None

    def _synthesize(self, task: str, results: list[str]) -> str:
        """综合多个子任务结果，生成最终回答。"""
        if len(results) == 1:
            return results[0]

        summary_parts = [f"## 任务: {task}\n"]
        for i, r in enumerate(results, 1):
            summary_parts.append(f"### 步骤 {i} 结果\n{r}\n")
        return "\n".join(summary_parts)

    def run_workflow(self, workflow_name: str, **kwargs) -> str:
        """执行预定义工作流。"""
        from agent_hub.workflows.engine import WorkflowEngine
        engine = WorkflowEngine(self)
        return engine.execute(f"workflows/{workflow_name}.yaml", **kwargs)
