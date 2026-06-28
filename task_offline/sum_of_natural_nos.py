
"""
Write a Python program to find the sum of natural numbers up to n

"""
n = int(input("n = "))

total = 0

for i in range(0,n+1):
    total += i

print("Sum of n natural numbers : ",total)
