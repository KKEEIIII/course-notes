"""校园课程笔记后端应用包。"""
from dataclasses import dataclass


@dataclass
class Note:
    id: int
    title: str
    content: str
    tags: list[str]
