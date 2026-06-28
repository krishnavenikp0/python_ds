
calories = [1200,1500,1700,1800,1900,2100,1900,2000]

# display all consumed calories

for cal in calories:
    print(cal)

print("*******")

# display calories > 1500

for cal in calories:
    if cal > 1500:
        print(cal)

print("*******")

# display calories < 1600

for cal in calories:
    if cal < 1600:
        print(cal)

print("*******")

# display calories in range(1500,2000)

for cal in calories:
    if cal >= 1500 and cal <= 2000:
        print(cal)

print("*******")

# display total calorie

total_calorie = 0
for cal in calories:
    total_calorie += cal
print("Total calorie is : ",total_calorie)

# display avg calorie

"""
count = 0
for cal in calories:
    count += 1
print("count :",count)
"""

count = len(calories)
print("Count : ",count)

avg_calorie = total_calorie/count
print("Avg calorie is : ",avg_calorie)
