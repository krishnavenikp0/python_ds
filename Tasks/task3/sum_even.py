"""
Display sum of even numbers from 50 to 100

"""

sum = 0

for num in range(50,101):

    if num % 2 == 0:
        sum = sum + num

print("the sum of even numbers :",sum)
 