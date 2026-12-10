print("Welcome to the HCF/GCD calculating program.")

def hcf(a, b):
    while b:
        a, b = b, a % b
    return abs(a)

num1 = int(input("Enter the second number: "))

num2 = int(input("Enter the first number: "))

print(hcf(num1, num2))