try:
    num1, num2 = eval(input("Enter two numbers: "))
    result = num1/num2
    print(f"The result is: {result}")
except ZeroDivisionError:
    print("Division by zero is not possible.")
except SyntaxError:
    print("Please follow the syntax for using evaluation input functions. (Seperate values with commas)")
except:
    print("Some issue has occured, check the input values.")
else:
    print("No issues have occured.")
finally:
    print("Here is a bonus for you. This is always here for you.")