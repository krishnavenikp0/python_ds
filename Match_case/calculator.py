

num1 = int(input("enter number1 : "))
num2 = int(input("enter number2 : "))

operation = input("enter operation (+,-,*,/): ")

match operation:

    case "+" : print(num1,"+",num2, "=", num1 + num2)

    case "-" : print(f"{num1} - {num2} = {num1 - num2}")

    case "*" : print(f"{num1} * {num2} = {num1 * num2}")

    case "/" : print(f"{num1} / {num2} = {num1 / num2}")

    case _: print("invalid")
