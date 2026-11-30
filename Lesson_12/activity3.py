rowsize = int(input("Enter height of the diamond: "))

num = 1

#Upper Half
for halfrowsize in range(rowsize):
    num = 1
    for space in range(rowsize-halfrowsize-1):
        print(" ", end="")
    for diamondnum in range(2*halfrowsize+1):
        print(num, end="")
        num += 1
    print()

#Lower Half
for halfrowsize in range(rowsize-1):
    num = 1       
    for space in range(halfrowsize+1):
        print(" ", end="")
    for diamondnum in range(2*rowsize-3-halfrowsize*2):
        print(num, end="")
        num += 1
    print()