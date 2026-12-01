def calculate_circumference(radius):
    pi = 3.14159
    circumference = 2 * pi * radius
    return circumference

r = float(input("Enter the radius of the circle: "))
result = calculate_circumference(r)
print(f"The circumference of a circle with radius {r} is: {result}")