
"""
display product of odd numbers from 10 to 20

"""
prod = 1

for num in range(10,21):

    if num % 2 != 0:
        prod = prod * num # prod *= num

print(prod)
