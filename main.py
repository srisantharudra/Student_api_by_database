from fastapi import FastAPI
from sqlmodel import SQLModel
from models import Student
from databases import engine
from router import router
app=FastAPI()
@app.on_event("startup")
def startup():
    SQLModel.metadata.create_all(engine)
app.include_router(router)
