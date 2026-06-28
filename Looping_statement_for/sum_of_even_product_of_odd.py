
"""
display sum of even numbers and product of odd numbers from 10 to 25

"""

sum = 0

prod = 1

for num in range(10,26):

    if num % 2 == 0:
        sum = sum + num
    else:
        prod = prod * num

print("Sum of even numbers : ",sum)

print("Product of odd numbers : ",prod)
