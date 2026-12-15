import json
from dataclasses import asdict
from pathlib import Path

from app.models import Note


def load_notes(path: Path) -> list[Note]:
    """从 JSON 文件读取笔记；文件不存在时返回空列表。"""
    if not path.exists():
        return []
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(raw, list):
            raise TypeError("最外层不是列表")
        return [Note(**item) for item in raw]
    except (json.JSONDecodeError, TypeError) as exc:
        raise ValueError(f"笔记文件格式错误：{path}") from exc


def save_notes(path: Path, notes: list[Note]) -> None:
    """把笔记列表以 JSON 格式写入文件。"""
    data = [asdict(note) for note in notes]
    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )