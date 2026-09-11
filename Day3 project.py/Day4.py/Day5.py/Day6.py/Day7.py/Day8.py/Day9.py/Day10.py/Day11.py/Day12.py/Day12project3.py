# The line `from random import randint` is importing the `randint` function from the `random` module
# in Python. This allows you to generate random integers using `randint()` without having to prefix
# it with `random.` every time you use it.
from random import randint
print("Welcome to the Number Guessing Game!")
print("I am thinking of a number between 1 and 100.")
answer = randint(1,100)
# import random
def check_answer(user_guess, actual_answer):
    if user_guess > actual_answer:
        print("Too high")
    elif user_guess < actual_answer:
        print("Too Low")
    else:
        print(f"You got it! The answer was {actual_answer}")
# Function to set the difficulty level
def set_difficulty():
    level = input("Choose a difficulty. Type 'Easy', 'Medium' or 'Hard':")
    if level == "Easy":
        return EASY_LEVEL_TURNS
    elif level == "Medium":
        return MEDIUM_LEVEL_TURNS
    else:
        return HARD_LEVEL_TURNS
# let the user guess a number
guess = int(input("Make a guess:"))
turns = set_difficulty()
print(f"You have {turns} attempts remaning to guess the number.")
while turns > 0:
    check_answer(guess, answer)
    turns -= 1
    if turns > 0:
        print("Guess again")
    