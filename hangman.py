import random

# Word list with hints
words = {
    "python": "A popular programming language",
    "computer": "An electronic machine",
    "internet": "Used for browsing and communication",
    "keyboard": "Used to type input",
    "software": "Programs and applications"
}

# Select random word
word, hint = random.choice(list(words.items()))
guessed_letters = []
lives = 6

print("🎯 Welcome to Hangman!")
print("Hint:", hint)

# Game loop
while lives > 0:
    display_word = ""
    
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    
    print("\nWord:", display_word)
    print("Lives left:", lives)
    
    # Check win condition
    if "_" not in display_word:
        print("🎉 Congratulations! You guessed the word correctly.")
        break

    guess = input("Guess a letter: ").lower()

    # Validation
    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter a single valid letter.")
        continue

    if guess in guessed_letters:
        print("⚠ You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess not in word:
        lives -= 1
        print("❌ Wrong guess!")

# Lose condition
if lives == 0:
    print("\n💀 Game Over!")
    print("The word was:", word)
