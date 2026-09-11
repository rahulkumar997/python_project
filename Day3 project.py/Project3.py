# Treasure Island Project
print("Welcome to the Treasure Island Adventure!")
print("Your mission is find the treasure.")
choice1 = input("you are at a cross road,where do you want to go ? Type 'left' or 'right'").lower()
if choice1 == "left":
    choice2 = input("You have come to a lake, there is an island in the middle of the lake. Type 'wait' for wait for a boat. Type 'swim' to swim according to the island.").lower()
    if choice2 == "wait":
        choice3 = input("You arrive at the island unharmed. there is a house with 3 doors. one red, one yellow and one is blue. which colour do you choose?").lower()
        if choice3 == "red":
            print("it is a room full of fire. Game Over.")
        elif choice3 == "yellow":
            print("You found the treasure! You Win!")
        elif choice3 == "blue":
            print("You enter a room of beasts. Game Over.")
        else:
            print("You choose a door that doesn't exits. Game Over.")
    else:
        print("You get attacked by an angry trout. Game Over.")
        