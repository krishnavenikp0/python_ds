"""
Ask the user to enter a number.
Display "Even" if the number is divisible by 2, otherwise display "Odd"

"""

num = int(input("enter a number :"))

if num % 2 == 0:
    print("the number is even")
else:
    print("the number is odd")
