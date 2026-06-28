"""
Bank Loan Eligibility Checker
    - Enter age and monthly salary.
    - Check whether the customer is eligible for a loan.

"""

age = int(input("Enter your age : "))

salary = int(input("Enter your monthly salary : "))

if age > 21 and age < 65 and salary > 10000:

    print("You are eligible for a bank loan")

else:

    print("Sorry you are not eligible")
