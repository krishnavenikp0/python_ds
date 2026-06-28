"""
Write a program to calculate discount:
Purchase amount:
<1000 → 5%
1000-5000 → 10%
>5000 → 15%

"""
amt = int(input("enter purchase amount : "))

if amt < 1000:

    amt = amt - (amt * 5)/100
    print("Total purchase amount with discount :",amt)

elif amt in range(1000,5001):

    amt = amt - (amt * 10)/100
    print("Total purchase amount with discount :",amt)

elif amt > 5000:

    amt = amt - (amt * 15)/100
    print("Total purchase amount with discount :",amt)

else:
    print("No discount applied")