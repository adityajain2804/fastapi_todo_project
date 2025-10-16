# main.py
from fastapi import FastAPI, HTTPException, Depends
from typing import List
import models, schemas, crud
from database import engine, Base, get_db
from sqlalchemy.orm import Session

# Database tables create karte hain (agar pehle nahi bani)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI ToDo App")

@app.get("/") # home page
def root():
    return {"message": "Welcome to FastAPI ToDo App"}

@app.get("/todos", response_model=List[schemas.TodoInDB])
def read_todos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    todos = crud.get_todos(db, skip=skip, limit=limit)
    return todos

@app.get("/todos/{todo_id}", response_model=schemas.TodoInDB)
def read_todo(todo_id: int, db: Session = Depends(get_db)):
    db_todo = crud.get_todo(db, todo_id)
    if db_todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return db_todo

@app.post("/todos", response_model=schemas.TodoInDB, status_code=201)
def create_todo(todo: schemas.TodoCreate, db: Session = Depends(get_db)):
    return crud.create_todo(db, todo)

@app.put("/todos/{todo_id}", response_model=schemas.TodoInDB)
def update_todo(todo_id: int, todo_update: schemas.TodoUpdate, db: Session = Depends(get_db)):
    updated = crud.update_todo(db, todo_id, todo_update)
    if updated is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return updated

@app.delete("/todos/{todo_id}", response_model=schemas.TodoInDB)
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_todo(db, todo_id)
    if deleted is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    # return deleted 
    return {
        "message": "Todo deleted successfully by Aditya Sir ✅",
        "todo_id": todo_id
    } 
