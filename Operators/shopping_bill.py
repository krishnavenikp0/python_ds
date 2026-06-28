"""
item_price = 950
quantity = 5
discount = 8% on total price
delivery charge = 47

find final amount

"""

item_price = 950
qty = 5

total_cost = item_price * qty

dis = total_cost * (8 / 100)

total = total_cost - dis

delivary_charge = 47

sub_total = total + delivary_charge

print("Final amount:", sub_total)
