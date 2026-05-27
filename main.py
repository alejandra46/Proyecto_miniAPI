from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr

app = FastAPI()

students = [
    {
        "id": 1,
        "name": "Laura Gómez",
        "email": "laura.gomez@email.com",
        "program": "Análisis y Desarrollo de Software",
        "active": True
    },
    {
        "id": 2,
        "name": "Andrés Martínez",
        "email": "andres.martinez@email.com",
        "program": "Producción Multimedia",
        "active": False
    }
]

class Student(BaseModel):
    name: str
    email: EmailStr
    program: str
    active: bool

@app.get("/")
def home():
    return {"message": "Bienvenido a Card API"}

# GET student by id
@app.get("/students/{id}")
def get_student(id: int):

    for student in students:
        if student["id"] == id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )

# POST create student
@app.post("/students", status_code=201)
def create_student(student: Student):

    new_student = {
        "id": len(students) + 1,
        "name": student.name,
        "email": student.email,
        "program": student.program,
        "active": student.active
    }

    students.append(new_student)

    return new_student

# GET filter by active
@app.get("/students")
def get_students(active: bool):

    filtered_students = []

    for student in students:
        if student["active"] == active:
            filtered_students.append(student)

    return filtered_students