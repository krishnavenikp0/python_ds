"""
Ask the user to enter a number.
Display "Multiple of 5" if divisible by 5, otherwise "Not a multiple of 5".

"""
num = int(input("enter a number : "))

if num % 5 ==0:
    print("the number is multiple of 5")
else:
    print("not the multiple of 5")
