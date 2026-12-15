from pathlib import Path

from app.models import Note
from app.storage import load_notes, save_notes


def show_note(note: Note) -> None:
    tag_text = "、".join(note.tags) if note.tags else "无标签"
    print(f"[{note.id}] {note.title}")
    print(f"内容：{note.content}")
    print(f"标签：{tag_text}")


if __name__ == "__main__":
    data_file = Path("notes.json")

    try:
        notes = load_notes(data_file)
    except ValueError as exc:
        print(f"读取失败：{exc}")
        notes = []

    print(f"读取到 {len(notes)} 条笔记")

    if not notes:
        notes.append(
            Note(
                id=1,
                title="Python 类型标注",
                content="给函数参数和返回值写上类型，方便阅读和检查。",
                tags=["Python", "基础"],
            )
        )
        save_notes(data_file, notes)
        print(f"没有数据，已写入 {data_file}")

    notes = load_notes(data_file)
    for note in notes:
        show_note(note)
