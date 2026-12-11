age = input("Enter your age: ")

try:
    true_age = int(age)

    if age < 0:
        print("ValueError: Age cannot be negative.")
    elif age % 2 == 0:
        print(f"Age {true_age} is even.")
    else:
        print(f"Age {true_age} is odd.")

except ValueError:
    print("ValueError: Please enter a valid integer (no decimals, letters, or special characters).")