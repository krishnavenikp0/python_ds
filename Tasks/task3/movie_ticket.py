"""
Write a program for movie ticket pricing:
Age < 12 → Rs.100
12-60 → Rs.200
>60 → Rs.150
Weekend → add Rs.50 extra

"""
age = int(input("Enter your age : "))

if age < 10:
    print("Movie ticket price is Rs.100")

elif age in range(12,61):
    print("Movie ticket price is Rs.200")

else:
    print("Movie ticket price is Rs.150")

 