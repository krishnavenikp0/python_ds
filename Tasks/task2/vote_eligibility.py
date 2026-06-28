"""
Ask the user to enter their age.
Display "Eligible to vote" if age is 18 or above, otherwise "Not eligible".

"""
age = int(input("enter your age:"))

if age >= 18 :
    print("Your are eligible to vote")
else:
    print("Your are not eligible to vote")
