

import random

db_number = random.randint(1,10)

attempt_count = 0

while(True):

    if attempt_count == 3:
        print("Failed to guess the number!")

        break
    attempt_count = attempt_count + 1

    user_input = int(input("Guess the number : "))

    if db_number == user_input:

        print(" You won...!")

        break
    print("Please try again!")

