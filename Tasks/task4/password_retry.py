"""
Password Retry System
Ask the user to enter a password. Keep asking until they enter the correct password "python123".

"""

db_password = "python123"

password = input("Enter password : ")

while(db_password != password):

    print("Wrong password! Try again!")

    password = input("Enter password : ")
