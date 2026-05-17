"""任务分解器 - 将复杂任务拆解为可执行的子任务"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Any

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None


@dataclass
class SubTask:
    description: str
    agent_name: str
    action: str
    priority: int = 0
    dependencies: list[int] = None

    def __post_init__(self):
        if self.dependencies is None:
            self.dependencies = []


class TaskDecomposer:
    """利用 LLM 将复杂任务分解为子任务序列。"""

    DECOMPOSE_PROMPT = """你是一个任务分解专家。根据用户任务和可用 Agent 列表，将任务分解为子任务。

可用 Agent:
{agents}

用户任务: {task}

请以 JSON 数组格式返回子任务列表，每个子任务包含:
- description: 子任务描述
- agent_name: 分配的 Agent 名称
- action: 要执行的动作

只返回 JSON，不要其他内容。示例:
[
  {{"description": "搜集相关信息", "agent_name": "researcher", "action": "search"}},
  {{"description": "编写代码", "agent_name": "coder", "action": "generate_code"}}
]"""

    def __init__(self, client=None, model: str = "mimo-v2.5-pro"):
        self.client = client
        self.model = model

    def decompose(self, task: str, agents: list) -> list[SubTask]:
        """将任务分解为子任务列表。"""
        if not self.client or not agents:
            return self._fallback_decompose(task, agents)

        agents_desc = "\n".join(
            f"- {a.name}: {a.role} (工具: {', '.join(a.tools) if a.tools else '无'})"
            for a in agents
        )

        try:
            resp = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "你是任务分解专家，只输出JSON。"},
                    {"role": "user", "content": self.DECOMPOSE_PROMPT.format(
                        agents=agents_desc, task=task
                    )},
                ],
                temperature=0.3,
                max_tokens=2000,
            )
            import json
            raw = resp.choices[0].message.content.strip()
            if raw.startswith("```"):
                raw = raw.split("\n", 1)[1].rsplit("```", 1)[0]
            items = json.loads(raw)
            return [
                SubTask(
                    description=i["description"],
                    agent_name=i["agent_name"],
                    action=i.get("action", "respond"),
                )
                for i in items
            ]
        except Exception:
            return self._fallback_decompose(task, agents)

    def _fallback_decompose(self, task: str, agents: list) -> list[SubTask]:
        """LLM 不可用时的降级分解。"""
        if not agents:
            return [SubTask(description=task, agent_name="default", action="respond")]
        return [
            SubTask(description=task, agent_name=agents[0].name, action="respond")
        ]
