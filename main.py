from fastapi import FastAPI,Depends
from database import session,engine
from schema import Notescreate
from dbmodel import Notes
import dbmodel
from sqlalchemy.orm import Session

app=FastAPI()

dbmodel.Base.metadata.create_all(bind=engine)

def get_db():
    db=session();
    try:
        yield db;
    finally:
        db.close();
    

@app.post("/notes")
def create_note(note:Notescreate,db : Session=Depends(get_db)):
    db_note=Notes(**note.model_dump()) #Notes is creating a db model object
    db.add(db_note)
    db.commit()
    db.refresh(db_note)
    return db_note

@app.get("/notes")
def get_note(db:Session=Depends(get_db)):
    db_notes=db.query(dbmodel.Notes).all()
    return db_notes

@app.get("/notes/{id}")
def getbyid(id:int,db:Session=Depends(get_db)):
    db_note=db.query(dbmodel.Notes).filter(dbmodel.Notes.id==id).first()
    if db_note:
        return db_note
    return "Note not found"


@app.put("/notes")
def edit_note(id:int,note:Notescreate,db:Session=Depends(get_db)):
    db_note=db.query(dbmodel.Notes).filter(dbmodel.Notes.id==id).first()
    if db_note:
        db_note.name=note.name;
        db_note.content=note.content;
        db.commit()
        return "Updated"
    else:
        return "Note not found"
    
@app.delete("/note")
def delete(id:int,db:Session=Depends(get_db)):
    db_note=db.query(dbmodel.Notes).filter(dbmodel.Notes.id==id).first()
    if db_note:
        db.delete(db_note)
        db.commit();
    else:
        "Product Not found"




