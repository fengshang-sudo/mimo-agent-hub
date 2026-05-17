"""插件基类"""
from __future__ import annotations
from abc import ABC, abstractmethod
from typing import Any


class Plugin(ABC):
    """所有插件的基类。"""

    name: str = "base_plugin"
    description: str = ""

    @abstractmethod
    def execute(self, action: str, params: dict[str, Any]) -> Any:
        ...

    def get_actions(self) -> list[str]:
        return ["execute"]
