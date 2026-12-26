from fastapi import APIRouter, HTTPException, status
from models.student import students
from schemas.student import(
    StudentCreate,
    StudentUpdate,
    StudentResponse
)

router = APIRouter(
    prefix = "/students",
    tags = ["Students"]
)

@router.get("/", response_model = list[StudentResponse])
def get_students():
    return students

@router.get("/{student_id}", response_model = StudentResponse)
def get_student_by_id(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student
    raise HTTPException(
        status_code = 404,
        detail = "Student not Found"
    )

@router.post("/", response_model = StudentResponse, status_code = status.HTTP_201_CREATED)
def add_student(student: StudentCreate):
    new_student = {
        "id": max([s["id"] for s in students], default=0) + 1,
        "name": student.name,
        "age": student.age,
        "email": student.email,
        "department": student.department
    }

    students.append(new_student)
    return new_student

@router.put("/{student_id}", response_model = StudentResponse)
def update_student(student_id: int, updated_data: StudentUpdate):
    for student in students:
        if student["id"] == student_id:
            student["name"] = updated_data.name
            student["age"] = updated_data.age
            student["email"] = updated_data.email
            student["department"] = updated_data.department
            return student
    raise HTTPException(
        status_code = 404,
        detail = "Student Not Found"
    )

@router.delete("/{student_id}")
def delete_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            return{
                "message": "Student removed Successfully"
            }
    raise HTTPException(
        status_code = 404,
        detail = "Student Not Found"
    )

