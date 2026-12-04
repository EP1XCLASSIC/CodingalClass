num = int(input("Enter a number to cube: "))

def cube(num):
    return num ** 3
def execcube(num):
    if num % 3 == 0:
        result = cube(num)
        print(f"{num} is divisible by 3. It's cube is {result}")
        return result
    else:
        print(f"{num} is not divisible by 3.")
        return

execcube(num)