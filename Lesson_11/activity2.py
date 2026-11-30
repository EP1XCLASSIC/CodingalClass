lowerbound = int(input("Enter the lower bound of the range you want to search: "))
upperbound = int(input("Enter the upper bound of the range you want to search: "))

for num in range(lowerbound,upperbound+1):
    flag=0
    if num>1:
        for factor in range(2, num):
            if num%factor == 0:
                flag = 0
                break
            flag =1
    if flag ==1:
        print(f"The number {num} is a prime number")