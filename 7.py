# Hardcoded secret number
secret_number = 7

# Initialize the user's guess variable
guess = 0

# Start a while loop to keep asking for guesses until the correct one is provided
while guess != secret_number:
    # Ask the user for their guess
    guess = int(input("Guess a secret number between 1 and 10: "))
    
    # Check if the guess is too low, too high, or correct
    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print("Congratulations! You've guessed the secret number!")
