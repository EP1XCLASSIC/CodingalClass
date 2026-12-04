print("This is a program to find factorials of numbers using recursive functions.")

n = int(input("\nEnter the number of which you want to find the factorial of: "))

def factorial(n):
    """
    This is the comparison to an iterative way of finding factorials in python.
    Better yet, just import the math library, why do we do this.
    """
    if n <= 1:
        return 1
    return n * factorial(n - 1)
print(f"The factorial of {n} is {factorial(n)}")