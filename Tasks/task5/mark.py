"""
Student Grade Calculator
Create a function that accepts marks and returns grade based on conditions.

"""
def grade_calculator(mark):

    if mark < 40:
        print("Fail")

    elif mark in range(40,60):
        print("Second class")

    elif mark in range(60,80):
        print("First class")

    elif mark in range(80,101):
        print("Distinction")

grade_calculator(39)
grade_calculator(92)
