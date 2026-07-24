from fastapi import APIRouter,HTTPException
from sqlmodel import Session,select
from databases import engine
from models import Student
router=APIRouter()
@router.get("/students",response_model=Student)
def read():
    with Session(engine) as session:
        students=session.exec(select(Student)).all()
        return students
@router.get("/students/{id}",response_model=Student)
def read1(id:int):
    with Session(engine) as session:
        student=session.get(Student,id)
        if student==None:
            raise HTTPException(status_code=404,detail="student not found")
        else:
            return student

@router.post("/students",response_model=Student)
def create(student:Student):
    with Session(engine) as session:
        session.add(student)
        session.commit()
        session.refresh(student)
        return student      
@router.put("/students/{id}",response_model=Student)
def update(id:int,updated_student:Student):
    with Session(engine) as session:
        student=session.get(Student,id)
        if(student==None):
            raise HTTPException(status_code=404,detail="student not found")
        else:
            student.name=updated_student.name
            student.age=updated_student.age
            student.location=updated_student.location
            session.commit()
            session.refresh(student)
            return student
@router.delete("/students/{id}")
def remove(id:int):
    with Session(engine) as session:
        student=session.get(Student,id)
        if student==None:
            raise HTTPException(status_code=404,detail="student not found")
        else:
            session.delete(student)
            session.commit()
            return "successfully Deleted"
        







    


