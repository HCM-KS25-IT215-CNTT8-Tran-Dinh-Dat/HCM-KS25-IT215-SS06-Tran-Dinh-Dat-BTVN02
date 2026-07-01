from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]

# ===== MODEL =====
class StudentCreate(BaseModel):
    code: str = Field(min_length=1)
    name: str = Field(min_length=1, strip_whitespace=True)
    email: str = Field(min_length=1, strip_whitespace=True)
    age: int = Field(gt=0)


class StudentUpdate(BaseModel):
    code = None
    name = None
    email = None
    age = None


# ===== GET + FILTER =====
@app.get("/students")
def get_students(keyword=None, min_age=None, max_age=None):

    result = students

    if keyword:
        keyword = keyword.lower()
        result = [
            s for s in result
            if keyword in s["name"].lower()
            or keyword in s["code"].lower()
            or keyword in s["email"].lower()
        ]

    if min_age is not None:
        min_age = int(min_age)
        result = [s for s in result if s["age"] >= min_age]

    if max_age is not None:
        max_age = int(max_age)
        result = [s for s in result if s["age"] <= max_age]

    return {
        "status": "success",
        "data": result
    }


# ===== GET BY ID =====
@app.get("/students/{student_id}")
def get_student_by_id(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return {"status": "success", "data": student}

    raise HTTPException(status_code=404, detail="Student not found")


# ===== CREATE =====
@app.post("/students", status_code=status.HTTP_201_CREATED)
def create_student(student: StudentCreate):

    for s in students:
        if s["code"] == student.code:
            raise HTTPException(status_code=400, detail="Code already exists")

    new_student = {
        "id": len(students) + 1,
        "code": student.code,
        "name": student.name,
        "email": student.email,
        "age": student.age
    }

    students.append(new_student)

    return {
        "status": "success",
        "data": new_student
    }


# ===== UPDATE =====
@app.put("/students/{student_id}")
def update_student(student_id: int, student: StudentCreate):

    for s in students:
        if s["id"] == student_id:

            s["code"] = student.code
            s["name"] = student.name
            s["email"] = student.email
            s["age"] = student.age

            return {"status": "success", "data": s}

    raise HTTPException(status_code=404, detail="Student not found")


# ===== DELETE =====
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    for i, s in enumerate(students):
        if s["id"] == student_id:
            del students[i]
            return {"status": "success"}

    raise HTTPException(status_code=404, detail="Student not found")