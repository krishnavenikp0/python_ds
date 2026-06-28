
"""
Write a Python program to find all Armstrong numbers within a given interval.

"""
for n in range(10,10001):

    num = n
    num_copy = n
    digit_count = 0

    while(n != 0):
        digit = n % 10
        digit_count += 1
        n = n // 10

    armstrong = 0
    
    while (num != 0):

        d = num % 10
        armstrong += d ** digit_count
        num = num // 10

    if num_copy == armstrong:
        print(armstrong,end=" ")
