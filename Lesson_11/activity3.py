number = input("Enter a number: ")

product = 1

for i in range(len(number)):
    left = 0
    right = 0

    for j in range(len(number)):
        if j < i:
            left += 1
        elif j > i:
            right += 1

    if abs(left - right) <= 1:
        product *= int(number[i])

print("Product of middle digit(s):", product)