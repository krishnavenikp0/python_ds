"""
Write a program to check number range:
1-50 → "Low"
51-100 → "Medium"
>100 → "High"
Otherwise → "Invalid input"

"""
num = int(input("Enter a number : "))

if num in range(1,51):
    print("Low")

elif num in range(51,101):
    print("Medium")

elif num > 100:
    print("High")

else:
    print("Invalid input")

