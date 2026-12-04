print("Welcome to the restaurant, this is a program to calculate how much you have to tip a waiter")

bill = int(input("\nEnter how much your bill is: "))

tip = int(input("Enter the percentage amount you want to tip: "))

def tipcalc(bill, tip):
    tip_amount = bill * (tip/100)
    total = bill + tip_amount
    print("\nTip amount: ", tip_amount)
    print("Total bill including tip amount is: ", total)
    return total

tipcalc(bill, tip)