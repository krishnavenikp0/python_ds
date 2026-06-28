
num = int(input("Enter a number :"))

sum = 0

while(num != 0):

    digit = num % 10
    sq = digit ** 2
    sum = sum + sq
    num = num // 10

print(sum)