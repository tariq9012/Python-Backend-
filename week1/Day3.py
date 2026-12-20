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