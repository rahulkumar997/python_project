# Higher Lower Game Project
# Display art
# Generate a random account from the game data
# Format the account data into printable format
# Ask user for a guess
# Check if the user is correct
# get the follower count of each account
# user if statement to check if user is correct
# give the feedback
# score keeping
# make the game repeatable
from Game_data import data
import random
# Format the account data into printable format
def format_data(account):
    """Takes the account data and returns the printable format."""
    account_name = account["name"]
    account_description = account["description"]
    account_country = account["country"]
    return f"{account_name}, a {account_description}, from {account_country}"
def check_answer(user_guess, a_followers, b_followers):
    # The line `""""""` in the `check_answer` function is a multi-line string that is used as a
    # docstring. Docstrings are used to provide documentation for functions, classes, or modules in
    # Python. In this case, the docstring is empty, which means there is no additional documentation
    # provided for the `check_answer` function. It is good practice to include a meaningful
    # description of what the function does within the docstring to help other developers understand
    # the purpose of the function.
    """Take a user guess and follower counts and returns if they got it right."""
    """Check if the user's guess is correct."""
    if a_followers > b_followers:
        # if user_guess == "A":
        #     return True
        # else:
        #     return False
        return user_guess == "A"
    else:
        return user_guess == "B"
score = 0
game_should_continue = True
account_b = random.choice(data)
while game_should_continue:
    account_a = account_b
    account_b = random.choice(data)

# Generate a random account from the game data
    account_a = random.choice(data)
    account_b = random.choice(data)
    if account_a == account_b:
        account_b = random.choice(data)
    print(f"Compare A: {format_data(account_a)}")
    print("Vs")
    print(f"Against B: {format_data(account_b)}")

    #Ask user for a guess
    guess = input("Who has more followers? Type 'A' or 'B':")
    # Check if the user is correct
    # is_correct = check_answer(guess, account_a["follower_count"], account_b["follower_count"])
    # get the follower count of each account
    a_followers_count = account_a["follower_count"]
    b_followers_count = account_b["follower_count"]
    is_correct = check_answer(guess, a_followers_count, b_followers_count )
    # Give the user feedback on their guess
    if is_correct:
        score += 1
        print(f"You're right! Current score: {score}")
    else:
        game_should_continue = False
        print(f"Sorry, that is wrong. Final score: {score}")
        game_should_continue = False