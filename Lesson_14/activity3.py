print("Welcome to the calculator program")

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("Choose any operator (+, -, *, /) for calculation.")

operator = input("Enter your operator (+, -, *, /): ")


def add(num1, num2):
    addition = num1 + num2
    return addition

def sub(num1, num2):
    subtraction = abs(num1 - num2)
    return subtraction

def mult(num1, num2):
    multiplication = num1 * num2
    return multiplication

def div(num1, num2):
    division = num1 / num2
    return division

if operator == "+":
    print(add(num1, num2), "is the sum of the numbers.")
elif operator == "-":
    print(sub(num1, num2), "is the difference of the numbers.")
elif operator == "*":
    print(mult(num1, num2), "is the product of the numbers.")
elif operator == "/":
    print(div(num1, num2), "is the division of the numbers")
else:
    print("Invalid operator. Syntax Error.")