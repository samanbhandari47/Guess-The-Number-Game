import random
from art import logo

# Print the Titles and Logos
print(logo)
print("Welcome to Number Guessing Game!!")
print("A number has been choosen between 1 and 100.")

# Storing a random value
number = random.randint(1,101)
print(f"for now the game number is: {number}")

# Choosing level
difficulty_level = input("Now choose a difficulty. Type 'Easy' or 'Hard': ").lower()


def game_structure(level, guess_number):
    
    # Creating attempts for loop
    if level == "easy":
        attempts = 10
    elif level == "hard":
        attempts = 5
        
   # Running the loop according to the level 
    print(f"You have {attempts} guesses in total. All the best!!")
    for i in range(attempts):
        guess = int(input("Make a guess: "))
        if guess > guess_number:
            print("Too High 😬. *Guess Again.*")
            print(f"You have {attempts-(i+1)} attempts remaining.")
        elif guess < guess_number:
            print("Too Low 😓. *Guess Again.*")
            print(f"You have {attempts-(i+1)} attempts remaining.")
        elif guess == guess_number:
            print(f"You have guessed the right number. The number was {guess_number}.")
            print("You won!!🥳. YAYYY 🌟")
            break
    else:
        print("Game Over!!, Sorry you have run out of guesses. 😔")


game_structure(level=difficulty_level, guess_number=number)

    

