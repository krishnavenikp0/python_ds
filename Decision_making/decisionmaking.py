"""
Decision making statements used to perform an action based on a set of conditions.

syntax:

if condition:
    stmt1
    stmt2
else:
    stmt3
    stmt4

"""
# even or odd

num = int(input("enter a number: "))

if num % 2 == 0:
    print("the number is even")
else:
    print("the number is odd")

