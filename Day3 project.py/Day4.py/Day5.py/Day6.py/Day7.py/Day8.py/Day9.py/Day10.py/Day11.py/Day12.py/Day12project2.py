# Number Guessing Game Project
"""
logo =
/ _ \_   _  ___  ___ ___  /__   \ |__   ___    /\ \ \_   _ _ __ ___ | |__   ___ _ __ 
/ /_\/ | | |/ _ \/ __/ __|   / /\/ '_ \ / _ \  /  \/ / | | | '_ ' _ \| '_ \ / _ \ '__|
/ /_\\| |_| |  __/\__ \__ \  / /  | | | |  __/ / /\  /| |_| | | | | | | |_) |  __/ |   
\____/ \__,_|\___||___/___/  \/   |_| |_|\___| \_\ \/  \__,_|_| |_| |_|_.__/ \___|_|        """
# from random import randint
print("Welcome to the Number Guessing Game!")
print("I am thinking of a number between 1 and 100.")
print("logo")
import random
random_number = random.randint(1, 100)
difficulty_level = input("Choose a difficulty. Type 'Easy', 'Medium' or 'Hard':")
if difficulty_level == "Easy":
    attempts = 10
elif difficulty_level == "Medium":
    attempts = 5
else:
    attempts = 3
guess = 0
# The `while 3 > 0:` statement creates a while loop that will continue to run as long as the condition
# `3 > 0` is true. Since 3 is always greater than 0, this condition will always be true, resulting in
# an infinite loop. This means that the code block inside the while loop will keep executing
# indefinitely unless there is a break statement or the loop is terminated in some other way.
while 3 > 0:
    print(f"You have {attempts} attempts remaining to guess the number.")
    guess = int(input("Make a guess:"))
    if guess > random_number:
        print("Too high")
    elif guess < random_number:
        print("Too low")
    else:
        print(f"You got it! The answer was {random_number}")
        break
    attempts -= 1
    if attempts == 0:
        print("You have run out of guesses, you lose")
    elif attempts > 0:
        print("Guess again")
    else:
        print(f"You have run out of the guesses, you lose. The answer was {random_number}")