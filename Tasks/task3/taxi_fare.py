"""
Write a program to calculate taxi fare:
First 5 km → Rs.10/km
Next 5 km → Rs.8/km
Remaining → Rs.5/km

"""
km = int(input("Enter the distance : "))

if km <=5:
    km = km * 10
    print("Your taxi fare is :",km)

elif km <=10:
    km = (5 * 10) + (km-5) * 8
    print("Your taxi fare is :",km)

else:
    km = (5 * 10) + (5 * 8) + (km - 10) * 5
    print("Your taxi fare is :",km)
    