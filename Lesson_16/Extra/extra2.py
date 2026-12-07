print("Welcome to Pizza Night!")
name = input("What's your name? Name: ")

print("--- Menu ---")
print("1. Margherita - $8")
print("2. Pepperoni - $10")
print("3. Veggie Supreme - $11")
print("4. BBQ Chicken - $12")

total_pizzas = 0
total_cost = 0

while True:
    choice = int(input("Pick a pizza (1-4): "))
    qty = int(input("How many? "))
    
    if choice == 1:
        total_cost += 8 * qty
    elif choice == 2:
        total_cost += 10 * qty
    elif choice == 3:
        total_cost += 11 * qty
    elif choice == 4:
        total_cost += 12 * qty
    else:
        print("Please pick 1 to 4")
        continue
    
    total_pizzas += qty
    
    more = input("Anything else? (yes/no): ")
    if more == "no":
        break

discount = 0
if total_pizzas > 3:
    member = input("Are you a member? (yes/no): ")
    if member == "yes":
        discount = total_cost * 10 // 100
        print("10% discount applied!")
    else:
        discount = total_cost * 5 // 100
        print("5% discount applied!")

final_total = total_cost - discount

print("\nSubtotal: $" + str(total_cost))
print("Discount: $" + str(discount))
print("Total: $" + str(final_total))

print("Please give us 5 stars!")

stars = int(input("Give us stars from 1 to 5: "))

for i in range(0, stars):
    print("⭐", end="")

print("\nThanks, " + name + "! Enjoy your pizza")