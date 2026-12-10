import random

choices = ["rock", "paper", "scissors"]

while True:
    user = input("Rock, paper, or scissors (or 'q' to stop)? ").lower()

    if user == "q":
        print("Bye!")
        break

    if user not in choices:
        print("Try again.")
        continue

    computer = random.choice(choices)
    print("Computer:", computer)

    if user == computer:
        print("Tie!")
    elif (
        (user == "rock" and computer == "scissors")
        or (user == "paper" and computer == "rock")
        or (user == "scissors" and computer == "paper")
    ):
        print("You win!")
    else:
        print("Computer wins!")