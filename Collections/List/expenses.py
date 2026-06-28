
expenses = [11000,12000,10000,13000,14000,15000]

print("Amount > 13.5k")
for amt in expenses:
    if amt > 13500:
        print(amt)

print("=======")


print("Amount < 14k")
for amt in expenses:
    if amt < 14000:
        print(amt)

print("=======")

print("Amount in between 12k and 15k")
for amt in expenses:
    if amt >= 12000 and amt <= 15000:
        print(amt)
