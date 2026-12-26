
# from fastapi import FastAPI
# from pydantic import BaseModel

# FastAPI application create karna
# app = FastAPI()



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








# Complete Day 9 Practice Project – Student API
# Ab hum ek choti si API banayenge jisme GET, POST, Path Parameters aur Query Parameters sab use honge

# students = [
#     {
#         "id": 1,
#         "name": "Tariq",
#         "age": 22,
#         "course": "AI"
#     },
#     {
#         "id": 2,
#         "name": "Aryan",
#         "age": 21,
#         "course": "DAA"
#     }
# ]

# class Student(BaseModel):
#     name: str
#     age: int
#     course: str

# @app.get("/students")
# def get_all_students():
#     return{
#         "students": students
#     }

# @app.get("/students/{student_id}")
# def get_student_by_id(student_id: int):
#     for student in students:
#         if student["id"] == student_id:
#             return student
#     return{
#         "message": "Student not found"
#     }

# @app.get("/search")
# def get_student_by_name(name: str):
#     for student in students:
#         if student["name"].lower() == name.lower():
#             return student
#     return{
#         "message": "Student not found"
#     }

# @app.post("/students")
# def create_student(student: Student):
#     new_student = {
#         "id": len(students) + 1,
#         "name": student.name,
#         "age": student.age,
#         "course": student.course
#     }

#     students.append(new_student)
#     return{
#         "message": "Student added successfully",
#         "student": new_student
#     }







# Pydantic Validation with Field()         Field() ---> rules define karta hai              EmailStr ---> email rule keliye use hota hai

# from fastapi import FastAPI
# from pydantic import BaseModel, Field, EmailStr

# app = FastAPI()

# class student(BaseModel):
#     name: str = Field(min_length=3, max_length=50)
#     age: int = Field(ge=18, le=60)
#     email: EmailStr
#     password: str

# @app.post("/students")
# def create_student(student: student):
#     return {
#         "message": "Student Added Successfully",
#         "Student": student
#     }












# Response Model — response_model  ---> API response mein password show nahi karna chahtay tu oss keliye response_model use hota hai
# from fastapi import FastAPI
# from pydantic import BaseModel, EmailStr

# app = FastAPI()

# class studentResponse(BaseModel):
#     id: int
#     name: str
#     age: int
#     email: EmailStr

# @app.get("/students", response_model=list[studentResponse])
# def get_student():
#     return[
#         {
#         "id": 1,
#         "name": "Tariq",
#         "age": 20,
#         "Email": "tariq@example.com",
#         "password": "tariq123"
#     }
#     ]








# Ab POST request mein 201 return karte hain:

# from fastapi import FastAPI, status
# from pydantic import BaseModel

# app = FastAPI()

# class Student(BaseModel):
#     name: str
#     age: int

# @app.post("/students", status_code=status.HTTP_201_CREATED)
# def create_student(student: Student):
#     return {
#         "message": "Student created successfully",
#         "student": student
#     }









# 404 code

# from fastapi import FastAPI, HTTPException
# app = FastAPI()

# students = [
#     {"id": 1, "name": "tariq"},
#     {"id": 2, "name": "aryan"},
#     {"id": 3, "name": "afaq"}
# ]

# @app.get("/students/{student_id}")
# def get_student(student_id: int):
#     for student in students:
#         if student["id"] == student_id:
#             return student
#     raise HTTPException(
#         status_code = 404,
#         detail = "Student not found"
#     )








from fastapi import FastAPI
from routers.students import router as student_router

app = FastAPI(
    title = "Student Management API",
    description = "A simple API to manage Students",
    version = "1.0.0"
)

app.include_router(student_router)

@app.get("/")
def home():
    return{
        "message": "Student Management API is Running"
    }


