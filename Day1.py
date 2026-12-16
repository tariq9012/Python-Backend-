# Variables And Data Types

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








# Day 2

#conditions

# example 1
# email = input("Enter your email: ")
# password = input("Enter your password: ")
# if email == "user@gmail.com" and password == "12345":
#         print("Login Successful")
# else:
#     print("invalid email or password!")




# Day 3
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