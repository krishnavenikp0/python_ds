"""
Print all numbers from 1 to n divisible by 5

"""

n = int(input("enter a number : "))

for num in range(1, n+1):

    if num % 5 == 0:
        print(num)

