from pathlib import Path

from app.store import NoteStore


if __name__ == "__main__":
    store = NoteStore(Path("notes.json"))
    print("现有笔记：", [note.title for note in store.list_notes()])

    new_note = store.add_note("高等数学", "第一章：函数与极限", ["数学"])
    print("新增笔记：", new_note.id, new_note.title)

    found = store.find_note(new_note.id)
    print("查询结果：", found)

    try:
        store.add_note("   ", "没有标题的笔记")
    except ValueError as exc:
        print("空标题被拒绝：", exc)

    deleted = store.delete_note(new_note.id)
    print("删除结果：", deleted)
    print("删除后笔记数：", len(store.list_notes()))