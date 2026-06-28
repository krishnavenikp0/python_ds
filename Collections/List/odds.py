
numbers = [10,11,12,7,8,9,12,13]

odds = []

for num in numbers:
    if num % 2 != 0:
        odds.append(num)
print("odds = ",odds)
