
while True:
    try:
        num = int(input("Take number input, dont take any multiple of 2 (warning): "))
        while num%2 == 0:
            print("Bye")
        print("Good job, you stayed safe.")
        break
    except:
        print("Invalid Input, go back.")