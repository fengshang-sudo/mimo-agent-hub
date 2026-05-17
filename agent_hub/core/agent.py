"""Agent 基类 - 多智能体协作的基本单元"""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Callable
from enum import Enum


class AgentStatus(Enum):
    IDLE = "idle"
    WORKING = "working"
    WAITING = "waiting"
    ERROR = "error"


@dataclass
class Message:
    role: str
    content: str
    metadata: dict = field(default_factory=dict)


class Agent:
    """单个 Agent 实例，封装角色、能力和对话历史。"""

    def __init__(
        self,
        name: str,
        role: str = "",
        system_prompt: str = "",
        tools: list[str] | None = None,
        temperature: float = 0.7,
    ):
        self.name = name
        self.role = role
        self.system_prompt = system_prompt or f"你是一个名为{name}的AI助手，角色定位：{role}。"
        self.tools = tools or []
        self.temperature = temperature
        self.status = AgentStatus.IDLE
        self.history: list[Message] = []
        self._custom_handlers: dict[str, Callable] = {}

    def register_handler(self, action: str, handler: Callable) -> None:
        """注册自定义动作处理器。"""
        self._custom_handlers[action] = handler

    def execute(self, action: str, input_data: Any, context: dict | None = None) -> str:
        """执行指定动作，返回结果。"""
        self.status = AgentStatus.WORKING
        try:
            if action in self._custom_handlers:
                result = self._custom_handlers[action](input_data, context or {})
            else:
                result = self._default_execute(action, input_data, context or {})
            self.status = AgentStatus.IDLE
            return result
        except Exception as e:
            self.status = AgentStatus.ERROR
            raise RuntimeError(f"Agent [{self.name}] 执行失败: {e}") from e

    def _default_execute(self, action: str, input_data: Any, context: dict) -> str:
        """默认执行逻辑，子类可覆盖。"""
        return f"[{self.name}] 收到任务: {action} | 输入: {input_data}"

    def add_message(self, role: str, content: str, **metadata) -> None:
        self.history.append(Message(role=role, content=content, metadata=metadata))

    def clear_history(self) -> None:
        self.history.clear()

    def __repr__(self) -> str:
        return f"Agent(name={self.name!r}, role={self.role!r}, status={self.status.value})"
