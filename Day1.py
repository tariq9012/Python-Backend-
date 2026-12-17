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