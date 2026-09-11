# Coffee Machine Program Requirements.
'''1. Prompt user by asking “What would you like? (espresso/latte/cappuccino):”
a. Check the user’s input to decide what to do next.
b. The prompt should show every time action has completed, e.g. once the drink is
dispensed. The prompt should show again to serve the next customer'''
# First of all , we are a create a menu with the ingredients and the cost of each drink.
# In form of a # In the provided code, the `dictionary` is not doing anything explicitly. It seems
# like there was a comment mentioning `dictionary`, but it is not being used or
# referenced in the code snippet you shared.
# dictionary.
menu = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
            "milk": 0
        },
        "cost": 120
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "coffee": 24,
            "milk": 150
        },
        "cost": 180
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "coffee": 24,
            "milk": 100
        },
        "cost": 200
    },
    "americano": {
        "ingredients": {
            "water": 300,
            "coffee": 18,
            "milk": 0
        },
        "cost": 150
    },
    "mocha": {
        "ingredients": {
            "water": 200,
            "coffee": 24,
            "milk": 150,
            "chocolate": 30
        },
        "cost": 220
    }
}
resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
    "chocolate": 50
}
    
# menu = {
#     "espresso": {
#         "ingredients": {"water": 50, "coffee": 18, "milk": 0},
#         "cost": 120
#     },
#     "latte": {
#         "ingredients": {"water": 200, "coffee": 24, "milk": 150},
#         "price": 180
#     },
#     "cappuccino": {
#         "ingredients": {"water": 250, "coffee": 24, "milk": 100},
#         "price": 200
#     },
#     "americano": {
#         "ingredients": {"water": 300, "coffee": 18, "milk": 0},
#         "price": 150
#     },
#     "mocha": {
#         "ingredients": {"water": 200, "coffee": 24, "milk": 150, "chocolate": 30},
#         "price": 220
#     }
# }

# resources = {
#     "water": 300,
#     "milk": 200,
#     "coffee": 100,
#     "chocolate": 50
# }
profit = 0
# Create a function to check if resources are sufficient to make the drink order.
def is_resource_sufficient(order_ingredients):
    """ Return True when order can be made, False if ingredients are insufficient """
    for item in order_ingredients:
        if order_ingredients[item] > resources[item]:
            print(f"Sorry there is not enough {item}.")
            return False
    return True
# Lets create a another function to process coins and check if the transaction is successful.
def process_coins():
    """Return the total calculated from coins inserted."""
    print("Please insert coins.")
    total = int(input("How many quarters?:")) * 0.25  #(quarter = 0.25)
    total += int(input("How many dimes?:")) * 0.1       # (dime = 0.1)
    total += int(input("How many nickles?:")) * 0.05    #(nickle = 0.05)
    total += int(input("How many pennies?:")) * 0.01    #(penny = 0.01)
    return total
# Create a another new function to check if the transaction is successful or not.
def is_transaction_successful(money_received, drink_cost):
    if money_received >= drink_cost:
        # The `global` keyword in Python is used to declare that a variable inside a function is
        # referring to a global variable defined outside the function. When you use `global` inside a
        # function, you are telling Python that the variable being referred to is not local to the
        # function but is a global variable defined in the outer scope.
        # Why we use global scope because profit is belongs to the local scope of the function and we want to access it outside the function as well.
        # The `round()` function in Python is used to round a number to a specified number of
        # digits after the decimal point. In the context of the code snippet you provided,
        # the `round()` function is being used to ensure that the change (the difference
        # between the money received and the drink cost) is rounded to 2 decimal places,
        # which is common for dealing with currency values.
        change = round(money_received - drink_cost, 2)
        print(f"Here is ${change} in change.")
        # Use round() function to round the change to 2 decimal places, which is common for currency values, round() = round_off
        global profit
        profit += drink_cost
        return True
    else:
        print("Sorry that's not enough money. Money refunded.")
        return False
# create a new function to make the coffee and deduct the requried ingredients from the resources.
def make_coffee(drink_name, order_ingredients):
    """ Deduct the required ingredients from the resources."""
    for item in order_ingredients:
        resources[item] -= order_ingredients[item]
        print(f"Here is your {drink_name} ☕☕☕☕☕☕. Enjoy!")
        
is_on = True
while is_on:
    choice = input("What would you like? (espresso/latte/cappuccino/americano/mocha):")
    if choice == "off":
        is_on = False
    elif choice == "report":
        print(f"Water: {resources['water']}ml")
        print(f"Milk: {resources['milk']}ml")
        print(f"Coffee: {resources['coffee']}g")
        print(f"Chocolate: {resources['chocolate']}g")
        print(f"Money: ${profit}")
    else:
        drink = menu[choice]
        print(drink)
        if is_resource_sufficient(drink["ingredients"]):
            # Process payment and serve the drink
            payment = process_coins()
            if is_transaction_successful(payment, drink["cost"]):
                make_coffee(choice, drink["ingredients"])
            # Do you want continue with the next order or not?
            should_continue = input("Do you want to continue? Type 'yes' or 'no':")
            if should_continue == "no":
                is_on = False
                

