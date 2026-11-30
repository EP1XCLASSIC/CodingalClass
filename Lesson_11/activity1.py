word = str(input("Enter your word (case sensitive): "))

character = str(input("Enter the character to check for: "))

i = 0
occurence = 0

while i<len(word):
    if word[i]==character:
        occurence += 1
    i += 1
print(f"Your selected character has appeared {occurence} times in your selected word")     