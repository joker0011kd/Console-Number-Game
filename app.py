import random

def number_guessing_game():
    print("=======================================")
    print("      WELCOME TO NUMBER GUESSING GAME   ")
    print("=======================================\n")

    secret_number = random.randint(1, 100)

    attempts = 0 

    while True:
        
        guess = input("Enter your guess (1 to 100): ")
       
        if not guess.isdigit():
            print("Invalid input! Please enter only numbers.\n")
            continue

        guess = int(guess)
        attempts += 1 

        if guess < secret_number:
            print("Too Low! Guess again.\n")
        elif guess > secret_number:
            print("Too High! Try again.\n")
        else:
           
            print("\n🎉 Congratulations! You guessed the number!")
            print(f"The correct number was {secret_number}.")
            print(f"You guessed it in {attempts} attempts.\n")
            break

    print("Thanks for playing the Number Guessing Game!")

number_guessing_game()
