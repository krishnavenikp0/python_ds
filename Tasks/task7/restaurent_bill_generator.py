
"""
Restaurant Bill Generator
   - Allow users to order multiple items.
   - Calculate and display the total bill.

"""
total = 0

print("Menu")
print("1. Meals - 110 rs")
print("2. Biriyani - 180 rs")
print("3. Fried rice - 140 rs")
print("4. Juice - 50 rs")
print("5. Tea - 15 rs")
print("6. Coffee - 20 rs")

while (True):
    
   order = int(input("Enter your order : "))

   if order == 1:
      item = "Meals"
      price = 110

   elif order == 2:
      item = "Biriyani"
      price = 180

   elif order == 3:
      item = "Fried rice"
      price = 140

   elif order == 4:
      item = "Juice"
      price = 50

   elif order == 5:
      item = "Tea"
      price = 15

   elif order == 6:
      item = "Coffee"
      price = 20

   elif order == 0:
      break

   else:
      print("This item does not exist!")
      break
  
   total = total + price
   
print("Your total bill is : ",total)
