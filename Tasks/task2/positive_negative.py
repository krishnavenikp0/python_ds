"""
Ask the user to enter a number.
Display "Positive" if number is greater than or equal to 0, otherwise "Negative".

"""
num = int(input("enter a number : "))

if num >= 0:
    print("the number is positive")
else:
    print("the number is negative")
