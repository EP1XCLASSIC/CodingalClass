print("This is a program to check if you are eligible to enter a U18 Sports Contest.")

try:
    age = int(input("Enter the age: "))
    if age >= 18:
        raise ValueError
    else:
        print("The age is under 18 and is valid.")
except:
    print("The age is invalid")