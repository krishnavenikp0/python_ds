"""
Write a program to display product of even numbers and sum of odd numbers from 10 to 20

"""
prod = 1
sum = 0

for num in range(10,21):

    if num % 2 == 0:
        prod = prod * num

    else:
        sum = sum + num

print("the product of even numbers : ",prod)

print("the sum of odd numbers :",sum)
