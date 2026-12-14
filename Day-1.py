# a = 10
# b = 3

# print(a + b) 
# print(a - b)
# print(a * b)
# print(a / b)
# print(a // b)
# print(a % b)
# print(a ** b)






#----------Task: AI Student Profile Generator----------

# Store all information in variables.

name = input("Enter your name: ")
age = int(input("Enter your age: "))
programming_language = input("Enter your programming language: ")
study_hours = float(input("Enter your daily study hours: "))
become_ai = input("Do you want to become an AI Engineer (yes/no): ").strip().lower() == "yes"


# Display all information.
print("Name:", name)
print("Age:", age)
print("Programming Language:", programming_language)
print("Daily study Hours:", study_hours)
print("Do you want to become an AI Engineer ?", become_ai)


# Display the data type of each variable.
print(type(name))
print(type(age))
print(type(programming_language))
print(type(study_hours))
print(type(become_ai))




# Calculate the number of study hours in seven days.

print("Weekly Study Hourse:", study_hours * 7) 