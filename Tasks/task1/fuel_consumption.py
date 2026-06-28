"""
Fuel Consumption
A bike travels 180 km using 6 liters of petrol. Petrol price is ₹110 per liter.

Task: Find:

 Mileage (km per liter)
 Total cost of petrol used
 Cost per km

"""
petrol_price_per_ltr = 110

km_traveled = 180

ltrs_of_petrol_used = 6

mileage = km_traveled / ltrs_of_petrol_used
print("Mileage km per liter:", mileage)

total_cost = ltrs_of_petrol_used * petrol_price_per_ltr
print("Total cost of petrol used:", total_cost)

cost_per_km = total_cost / km_traveled
print("Cost per km:",cost_per_km)
