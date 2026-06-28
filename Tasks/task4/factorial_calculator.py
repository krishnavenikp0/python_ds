"""
Factorial Calculator
Ask the user for a number and calculate its factorial using a while loop.

"""
num = int(input("Enter a number : "))
num_copy = num

fact = 1

while(num != 0):

    fact = fact * num
    num -=1

print(f"Factorial of {num_copy} is : {fact}")
