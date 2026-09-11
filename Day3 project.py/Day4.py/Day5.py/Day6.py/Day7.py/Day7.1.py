import random
word_list = ["cow" , "dog" , "cat" , "tiger" , "lion"]
chosen_word = random.choice(word_list)
print(chosen_word)
guess = input("Guess a latter:").lower()
for letter in chosen_word:
    if letter == guess:
        print("Right")
    else:
        print("Wrong")
    