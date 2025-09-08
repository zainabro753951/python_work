num1 = int(input("Enter first number:> "))
operator = input("Enter operator (+, -, *, /):> ")
num2 = int(input("Enter second number:> "))


def sum(num1, num2):
    return num1 + num2


def devision(num1, num2):
    return num1 // num2


def substraction(num1, num2):
    return num1 - num2


def multiplication(num1, num2):
    return num1 * num2


if operator == "+":
    sum = sum(num1, num2)
    print(f"Your ans is: {sum}")
elif operator == "-":
    sub = substraction(num1, num2)
    print(f"Your ans is: {sub}")
elif operator == "*":
    mul = multiplication(num1, num2)
    print(f"Your ans is: {mul}")
elif operator == "/":
    div = devision(num1, num2)
    print(f"Your ans is: {div}")
else:
    print("Invalid operation!")
