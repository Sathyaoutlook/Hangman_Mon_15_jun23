print('15.This is the Hangman Game')

import random

def get_word():
    word_list = ["python", "banana", "developer", "hangman", "elephant", "keyboard", "monitor"]
    return random.choice(word_list)

def play_game(word):
    guessed_letters = set()
    attempts = 6
    word_letters = set(word)
    display = ["_"] * len(word)

    print("🎮 Welcome to Hangman!")
    print("Guess the word by typing one letter at a time.")
    print("You have", attempts, "wrong attempts allowed.\n")

    while attempts > 0 and set(display) != word_letters:
        print("Word:", " ".join(display))
        guess = input("Guess a letter: ").lower()

        if not guess.isalpha() or len(guess) != 1:
            print("❌ Invalid input. Enter a single alphabet letter.\n")
            continue

        if guess in guessed_letters:
            print("⚠️ You already guessed that letter.\n")
            continue

        guessed_letters.add(guess)

        if guess in word_letters:
            print("✅ Correct!\n")
            for i, char in enumerate(word):
                if char == guess:
                    display[i] = guess
        else:
            attempts -= 1
            print(f"❌ Incorrect. Attempts left: {attempts}\n")

    if set(display) == word_letters:
        print("🎉 Congratulations! You guessed the word:", word)
    else:
        print("💀 Game Over! The word was:", word)

if __name__ == "__main__":
    word_to_guess = get_word()
    play_game(word_to_guess)
