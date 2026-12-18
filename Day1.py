# Day 1 — Variables & Data Types

# name= "Tariq"
# age= 20
# height= 5.9
# is_student= True
# salary= None

# print(salary)
# print(type(salary))





# User input

# age = int(input("Enter your age:"))
# print(type(15.5))




# Type Conversion

# age = "23"
# age = int("23")
# print(age+5)




# Day1 Examples

# Example 1
# birthYear = int(input("Enter your age: "))
# totalAge = 2026 - birthYear
# print("Your total Age", totalAge)


# Example 2
# length = int(input("Enter your length: "))
# width = int(input("Enter your width: "))
# area = length * width
# print("Your area: ", area)



# Example 3
# monthlySalary = int(input("Enter your Monthly Salary: "))
# AnnualSalary = monthlySalary * 12
# print("AnnualSalary: ", AnnualSalary)








# Day 2 — Conditions & Operators

#conditions

# example 1
# email = input("Enter your email: ")
# password = input("Enter your password: ")
# if email == "user@gmail.com" and password == "12345":
#         print("Login Successful")
# else:
#     print("invalid email or password!")




# Day 3 — For Loop & While Loop
# break in for loop
# for i in range(1,11):
#     if(i == 5):
#         break
#     print(i)


# continue in for loop
# for i in range(1,6):
#     if(i == 3):
#         continue
#     print(i)


# Example 1: Multiple Users Display
# users = ["Ali", "Ahmed", "Tahir", "Usman"]
# for user in users:
#     print("Welcome", user)





# Example 2: Login Attempts
# attempts = 0
# while attempts < 3:
#     password = input("Enter your password: ")
#     if password == "12345":
#         print("Login Successful")
#         break
#     else:
#         attempts += 1
#         print("Incorrect Password!")
# print("Login process completed")




# Example 3: Total Salary Calculate Karna
# salaries = [30000, 40000, 50000, 60000]
# total = 0
# for salary in salaries:
#     total = total + salary
# print("Total salary: ", total)





# Task: While loop use karke 1 se 100 tak tamam numbers ka sum calculate karo.
# i = 1
# sum = 0
# while i <= 100:
#     sum += i
#     i += 1 
# print(sum)




# Task : 1 se 30 tak numbers print karo, lekin jo numbers 3 se completely divide hote hain unko continue se skip karo.
# for i in range(1,31):
#     if i % 3 == 0:
#         continue
#     print(i)




# Task : List [70, 80, 90, 60, 100] ke tamam numbers ka sum aur average for loop se calculate karo.
# sum = 0
# totalAvg = 0
# List = [70, 80, 90, 60, 100]
# for list in List:
#     sum += list
#     totalAvg = sum / list
# print(sum)
# print(totalAvg)











# Day 4 – Python Lists, Tuples, Sets & Dictionaries

# Task 1: Ek list banao jis mein 5 student names hon. Loop use karke sab names print karo
# List = ["Tariq", "Aaryan", "Afaq", "Usman", "Hanan"]
# for list in List:
#     print(list)

# Task 2: Ek numbers list banao: [10, 20, 30, 40]. Is mein 50 append karo aur phir 20 remove karo
# List = [10, 20, 30, 40]
# List.append(50)
# List.remove(20)
# print(List)



# Task 3: Ek tuple banao jis mein apna name, age aur city store karo. Har value separately print karo.
# details = ("Tariq", "20", "Islamabad")
# print(details[2])







# Task 4: Ek set banao: {10, 20, 30, 10, 20, 40}. Iski length print karo. Output kitna aayega?
# Sets = {10, 20, 30, 10, 20, 40}
# print(Sets)



# Task 5: Ek student dictionary banao jisme name, age, course aur semester ho. Phir semester update karo.
# dictionary = {
#     "Name": "Tariq",
#     "age": 20,
#     "course": "AI",
#     "semester": "6th"
# }

# dictionary["semester"] = "7th"
# print(dictionary)




# dictionary = {
#     "sabon": 200,
#     "polaw": 300,
#     "Tamater": 200
# }

# for Name, Price in dictionary.items():
#     print(f"Product: {Name} | Price: {Price}")








# Day 5 – Python Functions, Parameters & Return




# Backend Example – User Registration
# Ab imagine karo frontend se user ka data backend ko receive hota hai.

# def user_register(name, email):

#     user = {
#         "name": name,
#         "email": email,
#         "status": "registered"
#     }

#     return user
# new_user = user_register("Tariq", "tariq858555@gmail.com")
# print(new_user)




# def calculate_discount(price, discount):
#     discount = price * (discount / 100)
#     finalPrice = price - discount
#     return finalPrice
# priceDiscount = calculate_discount(1000,10)
# print(priceDiscount)



# def validate_login(email, password):
#     if email == email and password == password:
#         return "Login Successful"
#     else:
#         return "Invalid Login"
# checkLogin = validate_login("tariq858555@gmail.com", "12345")
# print(checkLogin)










# Day 6 – Python Modules, Exception Handling & File Handling


# Exception Handling – try/except

# try:
#     number = int(input("Enter a number: "))
#     print(number)
# except ValueError:
#     print("Invalid input")
# else:
#     print("Your number is: ", number)
# finally:
#     print("Program finished")










# Backend Example
# Imagine karo API ko user ID receive hui, lekin woh invalid hai.

# def get_user(user_id):
#     try:
#         user_id = int(user_id)
#         return{
#             "user_id": user_id,
#             "status": "User found"
#         }
#     except ValueError:
#         return{
#             "error": "Invalid user"
#         }
# # print(get_user("101"))
# print(get_user("hello"))






# File Handling – Files Read & Write Karna

# Example 1: File Create & Write
# file = open("student.txt","w")
# file.write("Name: Tariq\n")
# file.write("Course: DAA\n")
# file.write("Semester: 6th")
# file.close()
# file = open("student.txt","r")
# content = file.read()
# print(content)
# file.close()









# JSON – Backend Development ke liye Important



# Python mein JSON handle karne ke liye built-in json module hai.
# import json
# user = {
#     "name": "Tariq",
#     "age": 20,
#     "email": "tariq858555@gmail.com"
# }
# json_data = json.dumps(user)
# print(json_data)




# import random
# number = random.randint(1,100)
# print(number)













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
    try:
        student_id = int(input("Enter student id: "))

        for student in students:
            if student["id"] == student_id:
                print("Student found", student)
                return
        print("Student Not Found!")
    except ValueError:
        print("Please Enter a valid ID: ")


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
        print("4. Delete Student")
        print("5. Save Data")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            display_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            delete_student()

        elif choice == "5":
            save_students()

        elif choice == "6":
            save_students()
            print("Program Closed")
            break

        else:
            print("Invalid Choice")


main()


