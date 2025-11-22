from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import get_db
from app.schemas import AnswerCreate, AnswerResponse
from app.crud import answers, questions

router = APIRouter(prefix="/answers", tags=["Answers"])


@router.post("/questions/{id}/answers/", response_model=AnswerResponse)
def add_answer(id: int, item: AnswerCreate, db: Session = Depends(get_db)):
    if not questions.get_question(db, id):
        raise HTTPException(400, "Question does not exist")
    return answers.create_answer(db, id, item)


@router.get("/{id}", response_model=AnswerResponse)
def get_answer(id: int, db: Session = Depends(get_db)):
    ans = answers.get_answer(db, id)
    if not ans:
        raise HTTPException(404, "Answer not found")
    return ans


@router.delete("/{id}")
def delete_answer(id: int, db: Session = Depends(get_db)):
    ans = answers.delete_answer(db, id)
    if not ans:
        raise HTTPException(404, "Answer not found")
    return {"status": "deleted"}