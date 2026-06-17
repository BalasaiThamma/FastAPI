from fastapi import FastAPI, Path , Body
from pydantic import BaseModel
app = FastAPI()


students = {
    1 : {
        'name' : 'John',
        'age' : 17,
        'year' : '11th'
    }
}

@app.get("/")
def index():
    return {"Hello": "World"}



@app.get("/get-student/{student_id}")
def get_student(
    student_id: int = Path(..., description="The ID of the student you want to view")):
    return students[student_id]


@app.get("/get-by-name")
def get_student(*, name: str):
    for student_id in students:
        if students[student_id]['name'] == name:
            return students[student_id]
    return {"Data": "Not Found"}



students = {}

class Student(BaseModel):
    name: str
    age: int
    year: str

@app.post("/create-student/{student_id}")
def create_student(student_id: int, student: Student):
    if student_id in students:
        return {"error": "Student already exists"}

    students[student_id] = student.dict()
    return students[student_id]