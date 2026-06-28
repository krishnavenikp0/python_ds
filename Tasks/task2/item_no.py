"""
Ask the user to enter total shopping items count.
If items are more than 10, display "Bulk order", else "Normal order".

"""
item_count = int(input("enter total count of items : "))

if item_count > 10:
    print("it is a bulk order")
else:
    print("it is a normal order")
