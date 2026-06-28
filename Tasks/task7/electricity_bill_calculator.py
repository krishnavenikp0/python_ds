
"""
Electricity Bill Calculator
   - Enter electricity units consumed.
   - Calculate bill based on slab rates.

"""

unit = int(input("Enter the electricity unit consumed : "))

if unit <= 100:
    bill = unit * 6
    
elif unit <= 200:
    bill = (100 * 6) + (unit - 100) * 10 

else:
    bill = (100 * 6) + (100 * 10) + (unit - 200) * 15

print("The total electricity bill : ", bill)
