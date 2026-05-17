"""会话记忆管理"""
from __future__ import annotations
from collections import deque
from dataclasses import dataclass, field


@dataclass
class MemoryEntry:
    role: str
    content: str
    metadata: dict = field(default_factory=dict)


class ConversationMemory:
    """滑动窗口会话记忆。"""

    def __init__(self, window_size: int = 50):
        self.window_size = window_size
        self._entries: deque[MemoryEntry] = deque(maxlen=window_size)

    def add(self, role: str, content: str, **metadata) -> None:
        self._entries.append(MemoryEntry(role=role, content=content, metadata=metadata))

    def get_context(self, last_n: int | None = None) -> list[dict]:
        entries = list(self._entries)
        if last_n:
            entries = entries[-last_n:]
        return [
            {"role": e.role, "content": e.content, **e.metadata}
            for e in entries
        ]

    def clear(self) -> None:
        self._entries.clear()

    def __len__(self) -> int:
        return len(self._entries)
