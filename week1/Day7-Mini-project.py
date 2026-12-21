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
import json
students = []

def load_students():
    global students
    try:
        with open("students.json", "r") as file:
            students = json.load(file)
    except FileNotFoundError:
        students = []
    except json.JSONDecodeError:
        students = []


def add_student():

    try:
        student_id = int(input("Enter your id: "))

        for student in students:
            if student["id"] == student_id:
                print("This ID already Exist")
                return
        
        name = input("Enter your name: ")
        age = int(input("Enter your age: "))
        course = input("Enter your course: ")

        student = {
        "id": student_id,
        "name": name,
        "age": age,
        "course": course
        }

        students.append(student)


        print("Student added Successfully")

    except ValueError:
        print("Please Enter valid numeric ID and age.")

# - All students display
def display_students():
    if len(students) == 0:
        print("Students not found!")
    else:
        for student in students:
            print("\n-------------")
            print("ID", student["id"])
            print("Name", student["name"])
            print("Age", student["age"])
            print("Course", student["course"])

def search_student():
    print("1. Search by ID: ")
    print("2. Search by Name: ")

    choice = input("Enter the choice 1/2: ")

    if choice == "1":
        try:
            student_id = int(input("Enter student id: "))

            for student in students:
                if student["id"] == student_id:
                    print("Student found", student)
                    return
            print("Student Not Found!")
        except ValueError:
            print("Please Enter a valid ID: ")
    elif choice == "2":
        name = input("Enter your name for searching: ").lower()
        found = False
        for student in students:
            if student["name"].lower() == name:
                        print("Student Found", student)
                        found = True
        if not found:
            print("Student not found")
    else:
        print("Invalid Choice")
        


def delete_student():
    try:
        student_id = int(input("Enter your ID: "))
        for student in students:
            if student["id"] == student_id:
                students.remove(student)
                print("Student Remove Successfully!")
                return
        print("Student not found!")
    except ValueError:
        print("Enter valid ID")


def update_student():
    try:
        student_id = int(input("Enter the student id where you want to update: "))
        for student in students:
            if student["id"] == student_id:
                print("\nStudent Found", student["name"], student["course"])
                print("1. Update Name")
                print("2. Update Course")
                print("3. Update Both")

                choice = input("What do you want to update (1/2/3): ")
                if choice == "1":
                    student["name"] = input("Enter your new name: ")
                    print("The student name has been updated successfully")
                elif choice == "2":
                    student["course"] = input("Enter your new course: ")
                    print("The student course has been updated successfully")
                elif choice == "3":
                    student["name"] = input("Enter your new name: ")
                    student["course"] = input("Enter your new course: ")
                    print("Name and Course has been updated successfully")
                else:
                    print("Invalid choice!")
                return
        print("Student not Found!")
    except ValueError:
        print("Please enter a valid numeric ID: ")


def total_students():
    return len(students)



def average_age():
    try:
        if len(students) == 0:
            print("No Students Found!")
            return

        total_age = 0
        for student in students:
            total_age += student["age"]
        avg = total_age / len(students)
        print("Average Students: ", round(avg,2))
    except ValueError:
        print("Please Enter valid info")

                


def save_students():
    with open("students.json", "w") as file:
        json.dump(students,file,indent=4)
    print("Data saved Successfully")


def main():
    load_students()

    while True:

        print("\n====Student Management System====")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Total Students")
        print("7. Average Students")
        print("8. Save Data")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            display_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            print("Total Students: ", total_students())

        elif choice == "7":
            average_age()

        elif choice == "8":
            save_students()

        elif choice == "9":
            save_students()
            print("Program Closed")
            break

        else:
            print("Invalid Choice")
            
main()
