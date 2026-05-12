import random
# List of predefined words
words = ["python", "apple", "house", "tiger", "chair"]
# Select a random word
word = random.choice(words)
# Variables
guessed_letters = []
incorrect_guesses = 0
max_guesses = 6
# Display hidden word
hidden_word = ["_"] * len(word)
print("Welcome to Hangman Game!")
# Game loop
while incorrect_guesses < max_guesses and "_" in hidden_word:
    print("\nWord:", " ".join(hidden_word))
    print("Incorrect guesses left:", max_guesses - incorrect_guesses)
    guess = input("Enter a letter: ").lower()
    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue
    guessed_letters.append(guess)
    # Check guess
    if guess in word:
        print("Correct guess!")
        # Reveal letters
        for i in range(len(word)):
            if word[i] == guess:
                hidden_word[i] = guess
    else:
        print("Wrong guess!")
        incorrect_guesses += 1

# Final result
if "_" not in hidden_word:
    print("\nCongratulations! You guessed the word:", word)
else:
    print("\nGame Over! The word was:", word)