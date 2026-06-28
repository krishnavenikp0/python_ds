"""
Fibonacci Series
Print Fibonacci series up to n terms using a while loop.

"""
n = int(input("Enter a number : "))

num1 = 0
num2 = 1
print(num1)
print(num2)
while num2 <= n:

    num = num1 + num2
    num1 = num2
    num2 = num
    print(num)
