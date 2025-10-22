from typing import List
from sqlalchemy.orm import Session
from . import models, schemas

def create_note(db: Session, note_in: schemas.NoteCreate) -> models.Note:
    note = models.Note(title=note_in.title, content=note_in.content)
    db.add(note)
    db.commit()
    db.refresh(note)
    return note

def get_notes(db: Session) -> List[models.Note]:
    return db.query(models.Note).order_by(models.Note.id.desc()).all()

def get_note(db: Session, note_id: int):
    return db.query(models.Note).filter(models.Note.id == note_id).first()

def update_note(db: Session, note_id: int, note_in: schemas.NoteCreate):
    note = get_note(db, note_id)
    if not note:
        return None
    note.title = note_in.title
    note.content = note_in.content
    db.add(note)
    db.commit()
    db.refresh(note)
    return note

def delete_note(db: Session, note_id: int) -> bool:
    note = get_note(db, note_id)
    if not note:
        return False
    db.delete(note)
    db.commit()
    return True
