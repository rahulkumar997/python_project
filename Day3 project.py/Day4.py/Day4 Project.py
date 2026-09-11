# Make a project Rock Paper Scissor Game
import random
print("Welcome to the Rock Paper Scissor Game!")
user_choice = input("What do you choose? Type 'rock', 'paper' or 'scissor'.).lower()")
computer_choice = random.randint(0,2)
if computer_choice == 0:
    computer_choice = "rock"
elif computer_choice == 1:
    computer_choice = "paper"
elif computer_choice == 2:
    computer_choice = "scissor"
    print(f"computer choose {computer_choice}")
if user_choice == computer_choice:
    print("It is draw.")
elif user_choice == "rock" and computer_choice == "scissor":
    print("You Win")
elif user_choice == "paper" and computer_choice == "rock":
    print("You win.")
    
elif user_choice == "scissor" and computer_choice == "paper":
    print("you loss")
elif user_choice == "rock" and computer_choice == "paper":
    print("You loss")
elif user_choice == "paper" and computer_choice == "scissor":
    print("you loss")
elif user_choice == "scissor" and computer_choice == "rock":
    print("You loss")
else:
    print("Invalid input. please choose 'rock', 'paper' or 'scissor'.".capitalize())