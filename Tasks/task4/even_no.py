"""
Even Numbers
Print all even numbers from 1 up to a user-given number.

"""
num = int(input("Enter a number : "))

for num in range(1,num + 1):

    if (num % 2 == 0):
        print(num)
