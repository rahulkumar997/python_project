# Blind Auction Project
# TODO- 1 = Ask the user for input
#TODO -2 = Save data into dictionary {name: price}
# TODO- 3 = weather if new bids to be edded
# TODO- 4 = Compare bids in dictionary
# name = input("What is your name?:")
# price = int(input("What is your bid?:"))
# bids = {}
# bids[name] = price
# bids= {}
# continue_bidding = True
# while continue_bidding:
#     name = input("What is your name?:")
#     price = int(input("What is your bid?:"))
#     bids[name] = price
#     should_continue = input("Are here any other bidder? Type 'Yes' or 'no'.\n")
#     if should_continue == 'no':
#         continue_bidding = False
#         find_highest_bidder
# compare bid in dictionary
# def find_highest_bidder(bidding_dictionary):
#     for bidder in bidding_dictionary:
#         bid_amount = bidding_dictionary[bidder]
#         if bid_amount > highest_bid:
#             highest_bid = bid_amount
#             winner = bidder
#     print(f"The winner is {winner} with a bid of ${highest_bid}.")
    
# bids = {}
# continue_bidding = True
# while continue_bidding:
#     name = input("What is your name?:")
#     price = int(input("What is your bid?:"))
#     bids[name] = price
#     should_continue = input("Are here any other bidder? Type 'Yes' or 'no'.\n")
#     if should_continue == 'no':
#         continue_bidding = False
#         find_highest_bidder(bids)
#     elif should_continue == "yes":
#         print("\n"*20)
def find_highest_bidder(bidding_dictionary):
    highest_bid = 0
    winner = ""

    for bidder in bidding_dictionary:
        bid_amount = bidding_dictionary[bidder]

        if bid_amount > highest_bid:
            highest_bid = bid_amount
            winner = bidder

    print(f"The winner is {winner} with a bid of ${highest_bid}.")


bids = {}
continue_bidding = True

while continue_bidding:
    name = input("What is your name?: ")
    price = int(input("What is your bid?: $"))

    bids[name] = price

    should_continue = input(
        "Are there any other bidders? Type 'yes' or 'no': "
    ).lower()

    if should_continue == 'no':
        continue_bidding = False
        find_highest_bidder(bids)

    elif should_continue == "yes":
        print("\n" * 20)
        