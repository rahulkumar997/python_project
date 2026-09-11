# # Make a Blackjack game 
# import random
# def deal_card():
#     """ Randomly returns a card from the deck. """
#     cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
#     card = random.choice(cards)
#     return cards
# # user_cards = []
# # computer_cards = []
# # for _ in range(2):
# #     new_card = deal_card()
# #     user_cards.append(new_card)
# #     computer_cards.append(new_card)
# #     # print(f"Your cards: {user_cards}, current score: {sum(user_cards)}")
    
# def calculate_score(cards):
#     if sum(cards) == 21 and len(cards) == 2:
#     # if 11 in cards and 10 in cards and len(cards) == 2:
#         return 0
#     if 11 in cards and sum(cards) > 21:
#         cards.remove(11)
#         cards.append(1)
#     return sum(cards)
# user_cards = []
# computer_cards = []
# for _ in range(2):
#     new_card = deal_card()
#     user_cards.append(new_card)
#     computer_cards.append(new_card)
# user_score = calculate_score(user_cards)
# computer_score = calculate_score(computer_cards)
# print(f"Your cards: {user_cards} current score: {user_score}")
# print(f"Computer first card: {computer_cards[0]}")
# if user_score == 0 or computer_score == 0 or user_score > 21:
#     is_game_over = True
# Make a Blackjack game
import random

def deal_card():
    """Randomly returns a card from the deck."""
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    card = random.choice(cards)
    return card


def calculate_score(cards):

    # Blackjack condition
    if sum(cards) == 21 and len(cards) == 2:
        return 0

    # Convert Ace from 11 to 1 if score > 21
    if 11 in cards and sum(cards) > 21:
        cards.remove(11)
        cards.append(1)

    return sum(cards)

def compare(user_score, computer_score):
    if user_score == computer_score:
        return "Draw 😒"
    elif computer_score == 0:
        return "Lose, opponent has BlackJack 😂"
    elif user_score == 0:
        return "Win with a BlackJack😎"
    elif user_score > 21:
        return "You want to much, you lose ..😒..."
    elif computer_score > 21:
        return "Opponent want to much you win ...😁...."
    elif user_score > computer_score:
        return "You win .....😘....."
    else:
        return "You Lose .......😁......"
    
user_cards = []
computer_cards = []
computer_score = -1
user_score = -1
is_game_over = False

# Deal 2 cards each
for _ in range(2):
    user_cards.append(deal_card())
    computer_cards.append(deal_card())
while not is_game_over:
# The line `user_score = calculate_score(user_cards)` is calculating the total score of the user's
# cards in a Blackjack game. It calls the `calculate_score` function and passes the `user_cards` list
# as an argument.
    user_score = calculate_score(user_cards)
    computer_score = calculate_score(computer_cards)

    print(f"Your cards: {user_cards}, current score: {user_score}")
    print(f"Computer first card: {computer_cards[0]}")

    # Check game over conditions
    if user_score == 0 or computer_score == 0 or user_score > 21:
        is_game_over = True
    else:
        user_should_deal = input("Type 'y' to get another card, type 'n' to pass: ")
        if user_should_deal == "y":
            user_cards.append(deal_card())
            # `user_score = calculate_score(user_cards)` is calculating the total score of the user's
            # cards by calling the `calculate_score` function and passing the `user_cards` list as an
            # argument. The function calculates the score based on the values of the cards in the list,
            # considering special cases like Blackjack (sum of 21 with 2 cards) and handling the Ace card
            # value conversion if needed. The calculated score is then stored in the `user_score` variable
            # for further use in the game logic.
            # user_score = calculate_score(user_cards)
        else:
            is_game_over = True
while computer_score != 0 and computer_score < 17:
    computer_cards.append(deal_card())
    computer_score = calculate_score(computer_cards)
print(f"Your final hand: {user_cards}, final score: {user_score}")
print(f"Computer final hand: {computer_cards}, final score: {computer_score}")
print(compare(user_score, computer_score))
