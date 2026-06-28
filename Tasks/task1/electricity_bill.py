"""

Electricity Bill Calculation
Electricity usage:

 First 100 units → ₹5/unit
 Next 100 units → ₹7/unit
 Remaining units → ₹10/unit

User consumed 250 units.

Task: Calculate total bill.

"""
#consumed_unit = 250
first_set = 100
next_set = 100
rem_set = 50

first_set_unit_rs = 5
next_set_unit_rs = 7
rem_set_unit_rs = 10

first_set_cost = first_set * first_set_unit_rs
next_set_cost = next_set * next_set_unit_rs
rem_set_cost = rem_set * rem_set_unit_rs

total_bill = first_set_cost + next_set_cost + rem_set_cost

print("Total electricity bill :", total_bill)

