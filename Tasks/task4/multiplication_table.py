"""
Multiplication Table
Ask the user for a number and print its multiplication table up to 10 using a while loop.

"""
num = int(input("Enter a number : "))

i = 1

while(i < 11):

    multiple = num * i
    print(f"{num} * {i} = {multiple}")
    i += 1
