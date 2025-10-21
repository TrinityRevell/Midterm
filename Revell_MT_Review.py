"""
Trinity Revell
COP1000 - 1
10/14/2025
This program simulates a simple lottery draw, allows the user to guess one number,and gives feedback based on the guess.
"""

# CONSANTS WINNING NUMBERS

import random

min_number = 1
max_number = 50

winning_number = random.randint(min_number, max_number)

print(f"The winning lottery number is: {winning_number}")

attempts = 1
guessed_correctly = False
#Getting user input
while attempts <= 3 and guessed_correctly == False:
   
        
    
    
    user_guess_raw = input(f"Guess the number between {min_number} and {max_number}: ")

    user_guess_number = int=(user_guess_raw)

    print()

    print("Invalid input. Please enter a whole number.")

    #Input validation

    if user_guess_number >= min_number and user_guess_number <= max_number:
        print(f"Your guess of {user_guess_number} is valid.")
        is_valid = True
        
    else:
            print(f"Error: Your guess must be between {min_munber} and {max_number}.")
            is_valid = False

    #Process the Guess and Provide Feedback
    if is_valid:
        if user_guess_number == winning_number:
             print("Congradulations! You guessed the winning number!")
             guessed_correctly = True
        elif user_guess_number < winning_number:
                 print("Too low! The winning number is higher.")
        else:
            print("Too high! The winning number is lower.")
    #Looping Bonus
    attempts += 1
    guessed_correctly = False


        

        


