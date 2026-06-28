"""
Electricity Bill Calculator
Ask user for units consumed. Calculate bill until user enters 0. Apply simple slab rates (you can define logic).

"""
while True:

    unit = int(input("Enter the unit : "))

    if unit == 0:
        break

    if unit <= 100:
        bill = unit * 5
    
    elif unit <= 200:
        bill = (100 * 5) + (unit - 100) * 8 

    else:
        bill = (100 * 5) + (100 * 8) + (unit - 200) * 10

    print(f"Total electricity bill is Rs.{bill}")
