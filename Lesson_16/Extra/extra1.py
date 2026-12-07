def get_change(total, price):
  return total - price


def vendingmachine():
  price = 100
  total = 0
  coins = [1, 5, 10, 25, 50, 100]

  print("Cost: 100 cents. Use 1, 5, 10, 25, 50, or 100.")

  while total < price:
    print(f"Total: {total}")
    coin = int(input("Insert coin: "))

    if coin in coins:
      total += coin
    else:
      print("Invalid coin!")

  print("Snack dispensed!")

  change = get_change(total, price)
  if change > 0:
    print(f"Change: {change}")
  else:
    print("No change.")


vendingmachine()