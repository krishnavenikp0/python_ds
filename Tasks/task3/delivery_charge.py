"""
Write a program to check shopping delivery:
Order amount > 2000 → Free delivery
1000-2000 → Rs.50 delivery
<1000 → Rs.100 delivery

"""
amt = int(input("Enter the amount :"))

if amt < 1000:
    print(f"Total amount is :{amt + 100}")

elif amt in range(1000,2001):
    print(f"Total amount is :{amt + 50}")

else:
    print(f"Free delivery unlocked, total amount is :{amt}")

