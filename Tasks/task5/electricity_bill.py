"""
Electricity Bill Calculator
Create a function to calculate electricity bill using slab system.

"""
def electricity_bill(unit):

    if unit <= 100:
        bill = unit * 5
    
    elif unit <= 200:
        bill = (100 * 5) + (unit - 100) * 8 

    else:
        bill = (100 * 5) + (100 * 8) + (unit - 200) * 10

    return bill
print(electricity_bill(275))
