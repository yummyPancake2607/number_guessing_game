import random
import time

def show_welcome_message():
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")
    print("You will have a limited number of chances to guess the correct number.")
    print("Let's get started!\n")

def get_difficulty():
    print("Please choose your difficulty level:")
    print("1. Easy (10 chances)")
    print("2. Medium (5 chances)")
    print("3. Hard (3 chances)")
    difficulty = input("Enter your choice (1, 2, or 3): ")
    return difficulty

def generate_number():
    return random.randint(1, 100)


def play_game():
    show_welcome_message()
    difficulty = get_difficulty()
    
    if difficulty == "1":
        chances = 10
    elif difficulty == "2":
        chances = 5
    elif difficulty == "3":
        chances = 3
    else:
        print("invalid choice! Defaulting to medium difficulty.")
        chances = 5
    
    secret_number = generate_number()
    print(f"Great you have {chances} to guess the correct number all the best! \n")

    attempts = 0
    while chances > 0:
        try:
            guess = int(input(f"Enter your guess ({chances} chances left): "))
        except ValueError:
            print("Please enter a valid number.")
            continue
        
        attempts += 1
        chances -= 1
        if guess == secret_number:
            print(f"Congratulations! You guessed the correct number in {attempts} attempts.")
            break
        elif guess < secret_number:
            print("Incorrect! The number is greater than your guess.")
        else:
            print("Incorrect! The number is less than your guess.")
        
        if chances == 0:
            print(f"Sorry, you've run out of chances. The correct number was {secret_number}.")
            break

    play_again()

def play_again():
    choice = input("\nDo you want to play again? (yes/no): ").strip().lower()
    if choice in ["yes", "y"]:  
        play_game()
    else:
        print("Thanks for playing! Goodbye.")

play_game()