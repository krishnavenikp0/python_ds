"""
Ask the user to enter speed.
If speed is greater than 60, display "Over speed", else "Normal speed".

"""
speed = int(input("enter the speed : "))

if speed > 60:
    print("Over speed")
else:
    print("Normal speed")
