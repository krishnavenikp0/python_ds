"""
num = ?

display PING if number / by 3
display PONG if number / by 5
display PINGPONG if number / by 15
invalid number otherwise

"""
num = int(input("enter a number : "))

if num % 15 == 0:
    print("PINGPONG")

elif num % 3 == 0:
    print("PING")

elif num % 5 == 0:
    print("PONG")

else:
    print("invalid number")