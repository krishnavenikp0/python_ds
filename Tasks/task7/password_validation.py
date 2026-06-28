
"""
Password Validation
   - Ask the user to enter a password.
   - Keep asking until the password meets the required conditions.

"""

print("Required conditions for Password")
print("*should be atleast 8 characters long *should contains digits and alphabets")

while True:
    
    digit = False
    alphabet = False

    password = input("Enter password : ")

    for ch in password:

        if ch.isdigit():
            digit = True

        if ch.isalpha():
            alphabet = True

    if len(password) >= 8 and digit and alphabet:
        print("Login Successfull !")
        break
    
