"""
Ask the user to enter temperature.
Display "Hot" if temperature is greater than 30, otherwise "Cool".

"""
temperature = int(input("enter your temperature :"))

if temperature >= 30:
    print("Temperature is Hot")
else:
    print("Temperature is cool")
