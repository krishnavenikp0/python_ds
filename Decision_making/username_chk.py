
db_username = "django@123"
db_pwd = "password@123"

username = input("enter username : ")
password = input("enter password : ")

if db_username == username and db_pwd == password:
    print("Access granted")
else:
    print("Access denied!")
