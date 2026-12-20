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