print("This program checks if a string entered has the alphabet a in it, and terminates it afterwards.")

text = input("Enter a string to check: ")   

found = False
for i in text:
    if i == "A" or i == "a":
        found = True
        break

if found:
    print('Alphabet "A" is present in the string.')
else:
    print('Alphabet "A" is not present in the string.')