"""
Shopping Cart Total
User enters item prices continuously. Stop when user types "done". Calculate total bill.

"""
total_bill = 0

while (True):

    item_price = input("Enter the item prices : ")

    if item_price == "done":
        break

    if item_price != "done":
        total_bill = total_bill + int(item_price)

print("The total bill : ",total_bill)
