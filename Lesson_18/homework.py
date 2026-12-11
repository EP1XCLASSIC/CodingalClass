import math

try:
    degree = int(input("Enter angle in degrees (integer): "))
    radius = math.radians(degree)

    sin_val = math.sin(radius)
    cos_val = math.cos(radius)

    print(f"sin({degree}) = {sin_val:.4f}")
    print(f"cos({degree}) = {cos_val:.4f}")

    if abs(cos_val) < 1e-12:
        print(f"tan({degree}) = Undefined")
    else:
        tan_val = math.tan(radius)
        print(f"tan({degree}) = {tan_val:.4f}")

except ValueError:
    print("ValueError: Please enter a valid integer.")