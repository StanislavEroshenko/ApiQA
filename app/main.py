from fastapi import FastAPI
from app.routers import questions, answers
from app.db import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(questions.router)
app.include_router(answers.router)