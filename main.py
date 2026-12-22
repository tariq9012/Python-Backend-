
from fastapi import FastAPI
from pydantic import BaseModel

# FastAPI application create karna
app = FastAPI()



# @app.get("/")
# def home():
#     return{
#         "Name": "Faraz Ahmed",
#         "University Name": "Iqra University"
#     }

# @app.get("/student")
# def student():
#     return {
#         "Name": "tariq",
#         "age": 20,
#         "semester": "6th"
#     }
# @app.get("/company")
# def company():
#     return{
#         "company name": "cloud tek",
#         "department": "bscs"
#     }

# @app.get("/students/{student_id}")
# def get_student(student_id: int):
#     return{
#         "student_id": student_id,
#         "status": "Student Details Requested"
#     }


# @app.get("/search")
# def search_name(name: str):
#     return{
#         "name": name,
#         "message": "Searching name"
#     }


# @app.get("/filter")
# def filter_students(course: str, semester: int):
#     return{
#         "Course": course,
#         "Semester": semester
#     }




# # First API route
# @app.get("/")
# def home():

#     return {
#         "message": "Welcome to Python Backend Development",
#         "status": "Success"
#     }


# # About API
# @app.get("/about")
# def about():

#     return {
#         "name": "Python Backend",
#         "framework": "FastAPI",
#         "week": 2
#     }



# class Student(BaseModel):
#     name: str
#     age: int
#     course: str

# @app.post("/students")
# def create_student(student: Student):
#     return{
#         "message": "Student Created Successfully",
#         "student": student
#     }



students = [
    {
        "id": 1,
        "name": "Tariq",
        "age": 22,
        "course": "AI"
    },
    {
        "id": 2,
        "name": "Aryan",
        "age": 21,
        "course": "DAA"
    }
]

class Student(BaseModel):
    name: str
    age: int
    course: str

@app.get("/students")
def get_all_students():
    return{
        "students": students
    }

@app.get("/students/{student_id}")
def get_student_by_id(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student
    return{
        "message": "Student not found"
    }

@app.get("/search")
def get_student_by_name(name: str):
    for student in students:
        if student["name"].lower() == name.lower():
            return student
    return{
        "message": "Student not found"
    }

@app.post("/students")
def create_student(student: Student):
    new_student = {
        "id": len(students) + 1,
        "name": student.name,
        "age": student.age,
        "course": student.course
    }

    students.append(new_student)
    return{
        "message": "Student added successfully",
        "student": new_student
    }

