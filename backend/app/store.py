from pathlib import Path

from app.models import Note
from app.storage import load_notes, save_notes


class NoteStore:
    def __init__(self, path: Path) -> None:
        self.path = path
        self.notes = load_notes(path)

    def list_notes(self) -> list[Note]:
        return self.notes

    def find_note(self, note_id: int) -> Note | None:
        for note in self.notes:
            if note.id == note_id:
                return note
        return None

    def add_note(self, title: str, content: str, tags: list[str] | None = None) -> Note:
        title = title.strip()
        if not title:
            raise ValueError("标题不能为空")

        new_id = 1
        for note in self.notes:
            if note.id >= new_id:
                new_id = note.id + 1

        note = Note(id=new_id, title=title, content=content, tags=tags or [])
        self.notes.append(note)
        save_notes(self.path, self.notes)
        return note

    def delete_note(self, note_id: int) -> bool:
        note = self.find_note(note_id)
        if note is None:
            return False
        self.notes.remove(note)
        save_notes(self.path, self.notes)
        return True