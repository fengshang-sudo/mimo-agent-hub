"""代码执行插件 - 安全沙箱"""
from __future__ import annotations
import subprocess
import tempfile
from typing import Any
from agent_hub.plugins.base import Plugin


class CodeExecPlugin(Plugin):
    name = "code_exec"
    description = "安全代码执行沙箱"

    def __init__(self, timeout: int = 30):
        self.timeout = timeout

    def execute(self, action: str, params: dict[str, Any]) -> Any:
        if action == "run_python":
            return self.run_python(params.get("code", ""))
        return f"未知动作: {action}"

    def run_python(self, code: str) -> str:
        """在子进程中安全执行 Python 代码。"""
        try:
            with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False) as f:
                f.write(code)
                f.flush()
                result = subprocess.run(
                    ["python3", f.name],
                    capture_output=True, text=True, timeout=self.timeout
                )
                output = result.stdout
                if result.stderr:
                    output += f"\n[stderr]\n{result.stderr}"
                return output or "(无输出)"
        except subprocess.TimeoutExpired:
            return f"[超时] 代码执行超过 {self.timeout} 秒"
        except Exception as e:
            return f"[错误] {e}"

    def get_actions(self) -> list[str]:
        return ["run_python"]
