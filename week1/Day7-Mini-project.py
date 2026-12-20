# Complete day 1 to day 6 Now day 7 mini project for day 7

# Project: Student Management System

# Project Objectives

# - Student add 
# - All students display 
# - Student search 
# - Student delete 
# - Student data JSON file mein save 
# - Invalid inputs handle 



# - Student add
# import json
# students = []

# def load_students():
#     global students
#     try:
#         with open("students.json", "r") as file:
#             students = json.load(file)
#     except FileNotFoundError:
#         students = []
#     except json.JSONDecodeError:
#         students = []


# def add_student():

#     try:
#         student_id = int(input("Enter your id: "))

#         for student in students:
#             if student["id"] == student_id:
#                 print("This ID already Exist")
#                 return
        
#         name = input("Enter your name: ")
#         age = int(input("Enter your age: "))
#         course = input("Enter your course: ")

#         student = {
#         "id": student_id,
#         "name": name,
#         "age": age,
#         "course": course
#         }

#         students.append(student)


#         print("Student added Successfully")

#     except ValueError:
#         print("Please Enter valid numeric ID and age.")

# # - All students display
# def display_students():
#     if len(students) == 0:
#         print("Students not found!")
#     else:
#         for student in students:
#             print("\n-------------")
#             print("ID", student["id"])
#             print("Name", student["name"])
#             print("Age", student["age"])
#             print("Course", student["course"])

# def search_student():
#     try:
#         student_id = int(input("Enter student id: "))

#         for student in students:
#             if student["id"] == student_id:
#                 print("Student found", student)
#                 return
#         print("Student Not Found!")
#     except ValueError:
#         print("Please Enter a valid ID: ")


# def delete_student():
#     try:
#         student_id = int(input("Enter your ID: "))
#         for student in students:
#             if student["id"] == student_id:
#                 students.remove(student)
#                 print("Student Remove Successfully!")
#                 return
#         print("Student not found!")
#     except ValueError:
#         print("Enter valid ID")


# def save_students():
#     with open("students.json", "w") as file:
#         json.dump(students,file,indent=4)
#     print("Data saved Successfully")


# def main():
#     load_students()

#     while True:

#         print("\n====Student Management System====")
#         print("1. Add Student")
#         print("2. Display Students")
#         print("3. Search Student")
#         print("4. Delete Student")
#         print("5. Save Data")
#         print("6. Exit")

#         choice = input("Enter your choice: ")

#         if choice == "1":
#             add_student()

#         elif choice == "2":
#             display_students()

#         elif choice == "3":
#             search_student()

#         elif choice == "4":
#             delete_student()

#         elif choice == "5":
#             save_students()

#         elif choice == "6":
#             save_students()
#             print("Program Closed")
#             break

#         else:
#             print("Invalid Choice")
            
# main()
