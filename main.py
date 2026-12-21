
from fastapi import FastAPI

# FastAPI application create karna
app = FastAPI()



@app.get("/")
def home():
    return{
        "Name": "Faraz Ahmed",
        "University Name": "Iqra University"
    }

@app.get("/student")
def student():
    return {
        "Name": "tariq",
        "age": 20,
        "semester": "6th"
    }
@app.get("/company")
def company():
    return{
        "company name": "cloud tek",
        "department": "bscs"
    }

@app.get("/students/{student_id}")
def get_student(student_id: int):
    return{
        "student_id": student_id,
        "status": "Student Details Requested"
    }


@app.get("/search")
def search_name(name: str):
    return{
        "name": name,
        "message": "Searching name"
    }


@app.get("/filter")
def filter_students(course: str, semester: int):
    return{
        "Course": course,
        "Semester": semester
    }




# First API route
@app.get("/")
def home():

    return {
        "message": "Welcome to Python Backend Development",
        "status": "Success"
    }


# About API
@app.get("/about")
def about():

    return {
        "name": "Python Backend",
        "framework": "FastAPI",
        "week": 2
    }
