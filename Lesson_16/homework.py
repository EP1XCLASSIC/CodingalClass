# Write a program to calculate the customer due amount after paying a bill of a certain amount

bill = int(input("Enter bill ($): "))
amount = int(input("Enter amount ($): "))

if amount >= bill:
    due = amount - bill
    print(f"Change: ${due}")
else:
    due = bill - amount
    print(f"Due: ${due}")