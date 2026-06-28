
expenses = [870,670,780,1200,1300,1400,870]

total = 0

for exp in expenses:
    
    total += exp

print("Total expense : ",total)

avg = total / len(expenses)
print("Average expense : ",round(avg))

# display expenses where expenses > avg expense

for exp in expenses:
    if exp > avg:
        print(exp)

# display the costly expense (maximum expense) 

costly_exp = expenses[0]

for exp in expenses:
    if exp > costly_exp:
        costly_exp = exp
print("Costly expense : ", costly_exp)

# display the cheapest expense (minimum expense)

cheapest_exp = expenses[0]

for exp in expenses:
    if exp < cheapest_exp:
        cheapest_exp = exp
print("Cheapest expense : ",cheapest_exp)
