from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import get_db
from app.schemas import QuestionCreate, QuestionResponse
from app.crud import questions

router = APIRouter(prefix="/questions", tags=["Questions"])


@router.get("/", response_model=list[QuestionResponse])
def list_questions(db: Session = Depends(get_db)):
    return questions.get_all_questions(db)


@router.post("/", response_model=QuestionResponse)
def create_question(item: QuestionCreate, db: Session = Depends(get_db)):
    return questions.create_question(db, item)


@router.get("/{id}", response_model=QuestionResponse)
def get_question(id: int, db: Session = Depends(get_db)):
    q = questions.get_question(db, id)
    if not q:
        raise HTTPException(404, "Question not found")
    return q


@router.delete("/{id}")
def delete_question(id: int, db: Session = Depends(get_db)):
    q = questions.delete_question(db, id)
    if not q:
        raise HTTPException(404, "Question not found")
    return {"status": "deleted"}