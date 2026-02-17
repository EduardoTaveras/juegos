wordWithoutVovels = ""

userWord = input("Ingrese la palabra: ")
# userWord = userWord.upper()

for letter in userWord:
    if letter == "A" or letter == "a":
        continue
    elif letter == "E" or letter == "e":
        continue
    elif letter == "I" or letter == "i":
        continue
    elif letter == "O" or letter == "o":
        continue
    elif letter == "U" or letter == "u":
        continue
    else :
        wordWithoutVovels += letter
print(wordWithoutVovels)