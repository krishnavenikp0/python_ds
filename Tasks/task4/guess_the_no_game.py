"""
Guess the Number Game
System sets a number (e.g., 7). User keeps guessing until correct. Show number of attempts.

"""
db_number = 7

attempt_count = 0

while(True):

    user_input = int(input("Guess the number : "))

    attempt_count = attempt_count + 1

    if db_number == user_input:

        print(" You won...!")

        break
    print("Please try again!")
print("Number of attempts : ",attempt_count)
