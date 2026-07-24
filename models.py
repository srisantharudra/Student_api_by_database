from sqlmodel import SQLModel,Field
class Student(SQLModel,table=True):
    id:int|None=Field(default=None,primary_key=True)
    name:str
    age:int
    location:str
    phone_number:int|None=Field(default=None)
    email:str|None=Field(default=None)

