import random

# List of words
words = ["python", "developer", "hangman", "computer", "programming"]

# Choose a random word
word = random.choice(words)

# Create empty display
guessed_word = ["_"] * len(word)

# Store guessed letters
guessed_letters = []

# Number of chances
chances = 6

print("Welcome to Hangman Game")

while chances > 0 and "_" in guessed_word:
    print("\nWord:", " ".join(guessed_word))
    print("Guessed letters:", guessed_letters)
    print("Chances left:", chances)

    guess = input("Enter a letter: ").lower()

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter")
        continue

    guessed_letters.append(guess)

    # Check if guess is correct
    if guess in word:
        print("Correct guess")
        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess
    else:
        print("Wrong guess")
        chances -= 1

# Final result
if "_" not in guessed_word:
    print("\nYou win. The word is:", word)
else:
    print("\nYou lose. The word was:", word)
