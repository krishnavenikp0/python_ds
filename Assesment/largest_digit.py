"""
Display largest digit in a number

"""

num = int(input("Enter a number :"))
large = 0

while(num != 0):

    digit = num % 10

    if digit > large:

        large = digit

    num = num // 10

print("Largest digit : ",large)
