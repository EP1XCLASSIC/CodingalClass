secret = 40
lives = 5


print("Welcome to the number guesser game.")

while lives > 0:
    guess = int(input("\nEnter any number between 1 and 50: "))

    if guess == secret:
        print("Wow, you beat the game. The secret number was indeed: ",secret)
        break
    else:
        diff = abs(secret - guess)
        if diff <= 10:
            print("You are hot.")
        elif diff <= 20:
            print("You are warm.")
        elif diff <= 30:
            print("You are cold.")
        else:
            print("You are ice cold.")

        lives -= 1

print("Remaining lives: ", end="")
for i in range(lives):
    print("❤️", end=" ")
print()

if lives == 0:
    print("You have lost the game, you could not guess the word and your lives ended. The class was: ",secret)