from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas, crud
from .database import engine, Base
from .deps import get_db

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.post("/notes", response_model=schemas.NoteRead, status_code=201)
def create_note(note: schemas.NoteCreate, db: Session = Depends(get_db)):
    return crud.create_note(db, note)

@app.get("/notes", response_model=list[schemas.NoteRead])
def list_notes(db: Session = Depends(get_db)):
    return crud.get_notes(db)

@app.get("/notes/{note_id}", response_model=schemas.NoteRead)
def read_note(note_id: int, db: Session = Depends(get_db)):
    n = crud.get_note(db, note_id)
    if not n:
        raise HTTPException(status_code=404, detail="Note not found")
    return n

@app.put("/notes/{note_id}", response_model=schemas.NoteRead)
def update_note(note_id: int, note: schemas.NoteCreate, db: Session = Depends(get_db)):
    updated = crud.update_note(db, note_id, note)
    if not updated:
        raise HTTPException(status_code=404, detail="Note not found")
    return updated

@app.delete("/notes/{note_id}", status_code=204)
def delete_note(note_id: int, db: Session = Depends(get_db)):
    ok = crud.delete_note(db, note_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Note not found")
