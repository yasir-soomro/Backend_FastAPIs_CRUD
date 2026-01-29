from fastapi import FastAPI
from pydantic import BaseModel
from uuid import uuid4
from typing import Union

app = FastAPI()

# ------------------ Models ------------------

class StudentModel(BaseModel):
    name: str
    age: int
    email: str
    grade: Union[str, int]


class StudentUpdate(BaseModel):
    name: str
    age: int
    email: str
    grade: Union[str, int]


# ------------------ Database ------------------

database = []

# ------------------ CRUD Operations ------------------

@app.post("/add-student")
async def add_student(student: StudentModel):
    student_data = {
        "id": str(uuid4()),
        "name": student.name,
        "age": student.age,
        "email": student.email,
        "grade": student.grade
    }

    database.append(student_data)

    return {
        "message": "Student added successfully",
        "student": student_data
    }


@app.get("/students")
def get_all_students():
    return database


@app.get("/students/{student_id}")
def get_student_by_id(student_id: str):
    for student in database:
        if student["id"] == student_id:
            return student

    return {"message": "Student not found"}


@app.put("/students/{student_id}")
def update_student(student_id: str, student: StudentUpdate):
    for stu in database:
        if stu["id"] == student_id:
            stu.update(student.dict())
            return {
                "message": "Student updated successfully",
                "student": stu
            }

    return {"message": "Student not found"}


@app.delete("/students/{student_id}")
def delete_student(student_id: str):
    for stu in database:
        if stu["id"] == student_id:
            database.remove(stu)
            return {"message": "Student deleted successfully"}

    return {"message": "Student not found"}
