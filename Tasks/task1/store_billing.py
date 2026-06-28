"""

Grocery Store Billing
A customer buys:

 Rice: 5 kg at ₹60/kg
 Sugar: 2 kg at ₹45/kg
 Oil: 1.5 liters at ₹150/liter

A discount of ₹100 is applied if the total exceeds ₹500.

Task: Calculate the final bill.

"""
rice_price = 60
rice_qty = 5
rice_total = rice_price * rice_qty

sugar_price = 45
sugar_qty = 2
sugar_total = sugar_price * sugar_qty

oil_price = 150
oil_qty = 1.5
oil_total = oil_price * oil_qty

dis_amt = 100

total = rice_total + sugar_total + oil_total

if total > 100:
    final_bill = total - dis_amt
    print("Final bill amount:", final_bill)
else:
    print("Final bill amount:",total)
