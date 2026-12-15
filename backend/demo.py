from app.models import Note


def show_note(note: Note) -> None:
    tag_text = "、".join(note.tags) if note.tags else "无标签"
    print(f"[{note.id}] {note.title}")
    print(f"内容：{note.content}")
    print(f"标签：{tag_text}")


if __name__ == "__main__":
    note = Note(
        id=1,
        title="Python 类型标注",
        content="给函数参数和返回值写上类型，方便阅读和检查。",
        tags=["Python", "基础"],
    )
    print(note)
    show_note(note)