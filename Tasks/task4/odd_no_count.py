"""
Odd Numbers Counter
Ask the user for a number and count how many odd numbers exist from 1 to that number.

"""
num = int(input("Enter a number : "))

count = 0

for num in range(1, num + 1):

    if num % 2 != 0:
        count += 1

print("Odd numbers count : ",count)
