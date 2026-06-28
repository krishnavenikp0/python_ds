"""
Write a program to display product of even numbers from 10 to 25

"""

prod = 1

for num in range(10,26):

    if num % 2 == 0:
        prod = prod * num

print("the product of even numbers :",prod)