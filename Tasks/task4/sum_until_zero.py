"""
Sum Until Zero
Ask the user to enter numbers continuously. Stop when they enter 0 and print the total sum.

"""
num = int(input("Enter a number : "))
sum = 0

while (num != 0):

    sum = sum + num

    num = int(input("Enter a number : "))

print("Sum : ",sum)
