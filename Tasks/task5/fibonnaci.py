"""
Fibonacci Series Function
Create a function to generate Fibonacci series up to n terms.

"""

def fibonacci(n):

    n1 = 0
    n2 = 1

    for i in range(n):

        print(n1, end= " ")
        num = n1 + n2
        n1 = n2
        n2 = num
        
    return n1

print(fibonacci(10))
