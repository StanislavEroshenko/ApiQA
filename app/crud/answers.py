from sqlalchemy.orm import Session
from app.models import Answer
from app.schemas import AnswerCreate


def create_answer(db: Session, question_id: int, data: AnswerCreate):
    answer = Answer(
        question_id=question_id,
        user_id=data.user_id,
        text=data.text
    )
    db.add(answer)
    db.commit()
    db.refresh(answer)
    return answer


def get_answer(db: Session, answer_id: int):
    return db.query(Answer).filter(Answer.id == answer_id).first()


def delete_answer(db: Session, answer_id: int):
    ans = get_answer(db, answer_id)
    if ans:
        db.delete(ans)
        db.commit()
    return ans