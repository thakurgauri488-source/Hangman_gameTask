
import random

# Hangman stages
hangman = [
    """
     -----
     |   |
         |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
         |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
     |   |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|   |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
         |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    /    |
    =========
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    / \\  |
    =========
    """
]

# Predefined words
words = ["apple", "tiger", "python", "mango", "house", "program"]


# Main game function
def play_game():

    word = random.choice(words)
    guessed_letters = []
    attempts = 6

    print("\nWelcome to Hangman Game!")
    print("Guess the hidden word!")
    print("You have 6 wrong attempts.")

    while attempts > 0:

        display = ""

        for letter in word:
            if letter in guessed_letters:
                display += letter + " "
            else:
                display += "_ "

        print("\nWord:", display)
        print("Attempts left:", attempts)

        guess = input("\nGuess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one letter!")
            continue

        if guess in guessed_letters:
            print("You already guessed this letter!")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("Correct Guess!")
        else:
            print("Wrong Guess!")
            attempts -= 1

        print(hangman[6 - attempts])

        if all(letter in guessed_letters for letter in word):
            print("\nCongratulations! You Won!")
            print("Correct word was:", word)
            break

    else:
        print("\nGame Over!")
        print("Correct word was:", word)

    print("\nYour guessed letters:", guessed_letters)


# Play again option
while True:

    play_game()

    again = input("\nDo you want to play again? (yes/no): ").lower()

    if again != "yes":
        print("\nThank you for playing Hangman!")
        break
