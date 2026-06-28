
def is_armstrong():

    num = int(input("Enter a number : "))

    num_copy = num

    digit_count = 0

    while(num != 0):
        digit = num % 10
        digit_count += 1
        num = num // 10

    armstrong = 0
    
    while (num_copy != 0):

        d = num_copy % 10
        armstrong += d ** digit_count
        num_copy = num_copy // 10

    return armstrong
print(is_armstrong())

