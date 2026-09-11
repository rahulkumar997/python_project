# import random
# word_list = ["cow","baboon","lion"]
# chosen_word = random.choice(word_list)
# print(chosen_word)
# # Create a placeholder for the letters in the chosen word
# placeholder = ""
# word_length = len(chosen_word)
# for position in range(word_length):
#     placeholder += "_"
# print(placeholder)
# game_over = False
# correct_letter = []
# while not game_over:
# # Ask the user to guess a letter and check if it is in the chosen word
#     guess = input("Guess a letter:").lower()
# # for position in range(word_length):
# #     letter = chosen_word[position]
# #     if letter == guess:
# #         placeholder = placeholder[placeholder.index("_", position)] = guess_all_extensions(type(placeholder))
# #         print("right")
# #     else:
# #         print("wrong")
    
#     display = ""
#     for letter in chosen_word:
        
#         if letter == guess:
#             display += letter
#             correct_letter.append(guess)
#         elif letter in correct_letter:
#             display += letter
#         else:
#             display += "_"
#     print(display)
#     if "_" not in display:
#         game_over = True
#         print("you win")
import random

word_list = ["cow", "baboon", "lion"]
chosen_word = random.choice(word_list)
print(chosen_word)

placeholder = ""
word_length = len(chosen_word)

for position in range(word_length):
    placeholder += "_"
print(placeholder)

game_over = False
correct_letter = []

while not game_over:
    guess = input("Guess a letter: ").lower()

    display = ""

    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_letter.append(guess)
        elif letter in correct_letter:
            display += letter
        else:
            display += "_"

    print(display)

    if "_" not in display:
        game_over = True
        print("You win 🎉")