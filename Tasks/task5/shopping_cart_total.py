"""
Shopping Cart Total
Create a function that accepts item prices and returns total bill amount.

"""
def shopping_cart_total():

    total_bill = 0

    while(True):

        item_price = int(input("Enter the item prices : "))
        
        if item_price == 0:

            break
        else:
            total_bill += item_price

    return total_bill
print(shopping_cart_total())
