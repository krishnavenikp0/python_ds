"""
if , elif , else : used for multiple conditions.

syntax :

if condition1:
    stmt1
    stmt2
elif condition2:
    stmt3
    stmt4
.
.
else:
    stmtx

"""
num = int(input("enter a number : "))

if num > 0:
    print("the number is positive")
elif num < 0:
    print("the number is negative")
elif num == 0:
    print("the number is zero")
else:
    print("Invalid number")
