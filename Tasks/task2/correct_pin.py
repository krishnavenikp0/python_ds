"""
Store a correct PIN 1234.
Ask the user to enter PIN.
Display "Access granted" or "Wrong PIN".

"""
db_pin = 1234

user_pin = int(input("enter the password : "))

if user_pin == db_pin:
    print("Access granted")
else:
    print("Wrong pin")
