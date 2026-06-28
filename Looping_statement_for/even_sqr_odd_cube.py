
"""
display the sum of square of even numbers and sum of cube of odd numbers from 5 to 10

"""

even_sum = 0
odd_sum = 0

for num in range(5,11):

    if num % 2 == 0:

        sqr = num ** 2
        even_sum = even_sum + sqr
    
    else:

        cube = num ** 3
        odd_sum = odd_sum + cube

print("Sum of square of even numbers : ", even_sum)

print("Sum of cube of odd numbers : ",odd_sum)
