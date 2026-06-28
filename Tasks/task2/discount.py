"""
Ask the user to enter bill amount.
If amount is 1000 or more, display "Discount applied", else "No discount".

"""
bill_amt = int(input("enter the bill amount : "))

if bill_amt >= 1000:
    print("Discount applied")
else:
    print("No discount")
