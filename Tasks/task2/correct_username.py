"""
Store a correct username "admin".
Ask user to enter username and check if it matches.
Display "Welcome" or "Invalid user".

"""
db_username = "admin"

username = input("enter username :")

if username == db_username:
    print("Welcome")
else:
    print("Invalid user")
