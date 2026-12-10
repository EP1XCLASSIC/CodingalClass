print("This is a number guessing program, you have 10 chances to guess a random number.")

import random

number = random.randint(1, 101)

for i in range(1,11):
    answer = int(input("Enter any number from 1 to 100, good luck: "))
    if answer == number:
        print("Wow you guessed correctly. Amazing 🏆")
        break
    else:
        print(f"It was wrong, you have {10 - i} chances left, keep guessing")

print("The answer was",number)