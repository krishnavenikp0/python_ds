"""
Write a program to check login:
If username and password match → "Login Successful"
If username correct but password wrong → "Incorrect Password"
Else → "User not found"

"""
db_username = "login123"

db_password = 98765

username = input("Enter username : ")

password = int(input("Enter password : "))

if db_username == username and db_password == password:
    print("Login successful")

elif db_username == username and db_password != password:
    print("Incorrect password")

else:
    print("User not found!")
