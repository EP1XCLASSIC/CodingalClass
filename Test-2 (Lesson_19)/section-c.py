def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    return a / b
def calculator():
    print("Welcome to calculator program.")
    print("Operations available: + (Addition), - (Subtraction), * (Multiplication), / (Division)")
    operation = input("Pick an operation from the list (+, -, *, /)")

    if operation not in ["+", "-", "*", "/"]:
        print("Invalid operation, please use the ones provided in the list.")
        return
    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
        if operation == "+":
            result = add(num1, num2)
        elif operation == "-":
            result = subtract(num1, num2)
        elif operation == "*":
            result = multiply(num1, num2)
        elif operation == "/":
            result = divide(num1, num2)
        print("The result of your calculation is:",result)
    except ValueError:
        print("Error: Please retry and enter numbers only.")
    except ZeroDivisionError:
        print("Error: Please retry and don't try to divide by zero.")
calculator()