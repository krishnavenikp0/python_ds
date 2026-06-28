"""
Write a program to calculate bank interest:
Age < 18 → 4%
18-60 → 6%
>60 → 8%

"""
amt = int(input("Enter the amount to deposit : "))

age = int(input("Enter your age : "))

if age < 18:
    interest = (amt * 4)/100

elif age in range(18,61):
    interest = (amt * 6)/100

else:
    interest = (amt * 8)/100

print("Your interest is : ",interest)
