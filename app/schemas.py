from pydantic import BaseModel, Field
from datetime import datetime
from typing import List


class AnswerBase(BaseModel):
    user_id: str = Field(..., min_length=1)
    text: str = Field(..., min_length=1)


class AnswerCreate(AnswerBase):
    pass


class AnswerResponse(AnswerBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True


class QuestionBase(BaseModel):
    text: str = Field(..., min_length=1)


class QuestionCreate(QuestionBase):
    pass


class QuestionResponse(QuestionBase):
    id: int
    created_at: datetime
    answers: List[AnswerResponse] = []

    class Config:
        orm_mode = True