import random

words = {
    "python": "Programming language",
    "camera": "Used for photography",
    "laptop": "Portable computer",
    "india": "Country in Asia",
    "pizza": "Popular fast food"
}

word, hint = random.choice(list(words.items()))

guessed_letters = []
attempts = 6

print("Hangman Game")
print("Hint:", hint)

while attempts > 0:
    display = ""

    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("Guessed:", guessed_letters)
    print("Attempts left:", attempts)

    guess = input("Enter letter: ").lower()

    if guess in guessed_letters:
        print("Already guessed.")
        continue

    guessed_letters.append(guess)

    if guess not in word:
        attempts -= 1
        print("Wrong.")

    if all(letter in guessed_letters for letter in word):
        print("\nYou guessed it:", word)
        break

else:
    print("\nGame over. Word was:", word)