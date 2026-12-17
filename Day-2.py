#  1------------- conditional Statements------------

# marks = 20

# if marks >= 40:
#     print("You Passed !")
# else: 
#     print("Failed !")







# marks = 85

# if marks >= 90:
#     print("Grade A")

# elif marks >= 75:
#     print("Grade B") 

# elif marks >= 60:
#     print("Grade C")

# elif marks >= 40:
#     print("Grade D")

# else: 
#     print("Fail")






# 2 ------------ Comparison operators -------------

# x = 10 

# print(x == 10)
# print(x > 5)
# print(x < 5)







# 3 ------------- Logical operator ------------------

# a. AND
# age = 24 
# has_degree = True

# if age >= 18 and has_degree:
#     print("Eligible")

# b. OR
# has_python = True
# has_java = False

# if has_java or has_python: 
#     print("Programming knowledge available")


# c. NOT
# is_blocked = False
# if not is_blocked:
#     print("Access allowed")








# 4. --------------Nested Conditions --------------------
# username = "admin"
# password = "12345"

# if username == "admin":

#     if password == "12345":
#         print("Login successful")

#     else:
#         print("Incorrect password")

# else:
#     print("Invalid username")






#  ------------------- Project: AI course Eligibility Checker ---------------------
name = input("Enter your Name:")
age = int(input("Enter your age:"))
know_python = input("Do you know python (yes/no):").strip().lower() == "yes"
know_maths = input("Do you know Mathematics (yes/no):").strip().lower() == "yes"


# .strip() to remove unnecessary spaces.
# .lower() to handle uppercase and lowercase input.
# == "yes" to convert the response into a Boolean.

if age >= 18 and know_maths and know_python:

        print("Hello", name, "!")
        print("Congratulations!")
        print("You are eligible for the AI course")
else: 
    print("You are not eligible for the AI course")



