import random

easy_words = ["apple", "train", "rubber", "burger", "boat"]
medium_words = ["banana", "phone", "compass", "pencil", "potato"]
hard_words = ["elephant", "diagram", "picture", "octopus", "antenna"]

print("Welcome to the password guessing game")
print("Chhose a difficulty level: easy, medium or hard")

level = input("Enter difficulty level: ").lower()
if level == "easy":
    secret = random.choice(easy_words)
if level == "medium":
    secret = random.choice(medium_words)
if level == "hard":
    secret = random.choice(hard_words) 
else:
    print("Invalid choice. Defaulting to easy level")
    secret = random.choice(easy_words)

attempts = 0
print("\nGuess the secret password")

while True:
    guess = input("Enter your guess: ").lower()
    attempts += 1

    if guess == secret:
        print(f"Congratulations! You guessed it in {attempts} attempts.")
        break

    hint = ""

    for i in range(len(secret)):
        if i < len(guess) and guess[i] == secret[i]:
            hint += guess[i]
        else:
            hint += "_"
    
    print("Hint", hint)
print("Game over")
    