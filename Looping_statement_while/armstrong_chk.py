

num = int(input("Enter a number :"))

num_copy = num

sum = 0

count = 0

while(num != 0):

    digit = num % 10
    count = count + 1
    num = num // 10

while(num_copy != 0 ):

    digit = num_copy % 10
    expo = digit ** count
    sum = sum + expo
    num_copy = num_copy // 10

print(sum)
