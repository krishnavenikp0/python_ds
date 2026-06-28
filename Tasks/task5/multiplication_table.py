"""
Multiplication Table Function
Write a function that prints the multiplication table of a given number.

"""
def multiplication_table(num):

    for i in range(1,11):
        
        result = num * i
        print(f"{num} * {i} = {result}")

multiplication_table(3)