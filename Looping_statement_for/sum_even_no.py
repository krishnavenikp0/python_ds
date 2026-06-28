"""
sum of even numbers from 10 to 20

"""

sum = 0

for num in range(10,21):

    if num % 2 == 0:
        sum = sum + num

print(sum)