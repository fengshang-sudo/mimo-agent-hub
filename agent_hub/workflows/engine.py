"""工作流引擎 - 解析和执行 YAML 工作流"""
from __future__ import annotations
import yaml
from typing import Any


class WorkflowEngine:
    """解析 YAML 工作流定义并按步骤执行。"""

    def __init__(self, orchestrator):
        self.orchestrator = orchestrator

    def execute(self, workflow_path: str, **kwargs) -> str:
        """执行指定的工作流文件。"""
        with open(workflow_path, "r") as f:
            definition = yaml.safe_load(f)

        name = definition.get("name", "unnamed")
        steps = definition.get("steps", [])
        results = []
        prev_output = ""

        for step in steps:
            agent_name = step.get("agent", "")
            action = step.get("action", "respond")
            input_template = step.get("input", "{task}")
            condition = step.get("condition")

            # 条件判断
            if condition and not self._eval_condition(condition, prev_output):
                continue

            # 渲染输入
            input_data = input_template.format(
                task=kwargs.get("task", ""),
                prev_output=prev_output,
                **kwargs,
            )

            agent = self.orchestrator.get_agent(agent_name)
            if agent is None:
                results.append(f"[跳过] Agent '{agent_name}' 未注册")
                continue

            result = agent.execute(action, input_data, {"task": kwargs.get("task", "")})
            prev_output = result
            results.append(result)

        return f"## 工作流: {name}\n\n" + "\n\n".join(
            f"### 步骤 {i+1}\n{r}" for i, r in enumerate(results)
        )

    def _eval_condition(self, condition: str, prev_output: str) -> bool:
        """简单条件评估。"""
        if condition == "has_issues":
            return "问题" in prev_output or "issue" in prev_output.lower()
        if condition == "always":
            return True
        return True
