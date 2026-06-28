"""
Diplay the largest and smallest digit in a number

"""

num = int(input("Enter a number :"))

large = 0
small = num % 10

while(num != 0):

    digit = num % 10

    if digit > large:
        large = digit
    
    if digit < small:
        small = digit

    num = num // 10

print(f"Largest digit : {large}, Smallest digit : {small}")
