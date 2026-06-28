"""
E-commerce Order Calculation
An online store has the following pricing:

 Item price = ₹750
 Quantity = 4
 Discount = 10% on total price
 Delivery charge = ₹50 (only if the total after discount is less than ₹2000)

Task: Calculate the final amount to be paid.

"""

item_price = 750
qty = 4
delivery_charge = 50

total_price = item_price * qty

dis = total_price * (10 / 100)

final_price = total_price - dis

if final_price < 2000:
 print("The final price:",final_price + delivery_charge)
else:
 print("The final price:", final_price)
