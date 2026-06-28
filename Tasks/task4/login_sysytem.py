"""
Login System with Attempt Limit
User gets only 3 attempts to enter correct username and password. If failed, display "Account Locked".

"""

db_username = "user"
db_password = 9876

attempt_count = 0

while(True):

    if attempt_count == 3:
        print("Account Locked")

        break
    attempt_count = attempt_count + 1

    username = input("Enter username : ")
    password = int(input("Enter password : "))

    if (db_username == username and db_password == password):

        print(" Welcome ")

        break
    print("Please try again!")
