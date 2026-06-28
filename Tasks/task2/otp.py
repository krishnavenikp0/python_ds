"""
Store a correct OTP 5678.
Ask user to enter OTP.
Display "Verified" or "Invalid OTP".

"""
db_otp = 5678

user_otp = int(input("enter otp : "))

if user_otp == db_otp:
    print("Verified")
else:
    print("Invalid otp")
