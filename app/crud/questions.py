from sqlalchemy.orm import Session
from app.models import Question
from app.schemas import QuestionCreate


def create_question(db: Session, data: QuestionCreate):
    q = Question(text=data.text)
    db.add(q)
    db.commit()
    db.refresh(q)
    return q


def get_all_questions(db: Session):
    return db.query(Question).all()


def get_question(db: Session, question_id: int):
    return db.query(Question).filter(Question.id == question_id).first()


def delete_question(db: Session, question_id: int):
    q = get_question(db, question_id)
    if q:
        db.delete(q)
        db.commit()
    return q