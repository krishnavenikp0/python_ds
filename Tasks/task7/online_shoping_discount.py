
"""
Online Shopping Discount
   - Enter purchase amount.
   - Apply discount based on purchase value.
   - Display final amount.

"""
purchase_amt = int(input("Enter the purchase amount : "))

if purchase_amt >= 2500:
    total_bill = purchase_amt - 250

elif purchase_amt >= 1500:
    total_bill = purchase_amt - 150

elif purchase_amt >= 500:
    total_bill = purchase_amt - 50

else:
    total_bill = purchase_amt

print("Your total bill after discount applied : ",total_bill)
