# if mod 20 = 0 then twist, mod 15 = 0, then null (nothing), then mod 5 = 0 then fizz, and mod 3 = 0 gives buzz

start = int(input("Enter the start of the range: "))
end = int(input("Enter the end of the range: "))

for num in range(start, end + 1):
    if num % 20 == 0:
        print(f"{num}: twist")
    elif num % 15 == 0:
        pass
    elif num % 5 == 0:
        print(f"{num}: fizz")
    elif num % 3 == 0:
        print(f"{num}: buzz")
    else:
        print(f"{num}: {num}")