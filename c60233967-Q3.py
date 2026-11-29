import random

def play_guessing_game(max_attempts):
    secret_number = random.randint(1, 100)

    print("I'm thinking of a number between 1 and 100.")
    print("You have 5 guesses to find it.\n")

    for attempts in range(1, max_attempts+1): 
        while True:
            try:
                guess = int(input(f"Attempt {attempts}. Enter your guess: "))
                if 1 <= guess <= 100:
                    break
                print("Please enter a number between 1 and 100.")
            except ValueError:
                print("Invalid input. Please enter a whole number.")

        if guess == secret_number:
            print(f"You got it. The number was {secret_number}. You won in {attempts} attempt(s).")
            return
        elif guess < secret_number:
            print("Too low.\n")
        else:
            print("Too high.\n")

    print(f"Out of guesses. You lost. The secret number was {secret_number}.")

play_guessing_game(5)