"""文件操作插件"""
from __future__ import annotations
import os
from typing import Any
from agent_hub.plugins.base import Plugin


class FileOpsPlugin(Plugin):
    name = "file_ops"
    description = "文件读写操作"

    def __init__(self, base_dir: str = "."):
        self.base_dir = base_dir

    def execute(self, action: str, params: dict[str, Any]) -> Any:
        if action == "read":
            return self.read_file(params.get("path", ""))
        elif action == "write":
            return self.write_file(params.get("path", ""), params.get("content", ""))
        elif action == "list":
            return self.list_dir(params.get("path", "."))
        return f"未知动作: {action}"

    def read_file(self, path: str) -> str:
        full = os.path.join(self.base_dir, path)
        try:
            with open(full, "r") as f:
                return f.read()
        except Exception as e:
            return f"[错误] {e}"

    def write_file(self, path: str, content: str) -> str:
        full = os.path.join(self.base_dir, path)
        try:
            os.makedirs(os.path.dirname(full), exist_ok=True)
            with open(full, "w") as f:
                f.write(content)
            return f"已写入: {full}"
        except Exception as e:
            return f"[错误] {e}"

    def list_dir(self, path: str) -> str:
        full = os.path.join(self.base_dir, path)
        try:
            items = os.listdir(full)
            return "\n".join(items)
        except Exception as e:
            return f"[错误] {e}"

    def get_actions(self) -> list[str]:
        return ["read", "write", "list"]
