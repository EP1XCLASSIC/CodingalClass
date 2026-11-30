size = int(input("Enter the size of the triangle: "))
x = 1
for i in range(size):
    for j in range(i+1):
        print(x," ",end="")
        x += 1
    print()