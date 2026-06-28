
"""
Bus Ticket Fare Calculator
   - Enter passenger age.
   - Calculate fare based on age category.

"""
age = int(input("Enter your age : "))

basic_fare = 20

if age >= 60:
    fare = basic_fare

elif age >= 25:
    fare = basic_fare + 20

elif age >= 10:
    fare = basic_fare + 5

else:
    print("Children below age 10, Bus fare is free!!!!")

print(f"Your bus fare is : {fare} Rs")
