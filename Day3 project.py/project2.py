# Python Pizza Order
''' Based on the user order,work out there bill.use the bill input()
.function to get the order total.to their order and tell them how much they have to pay.
small pizza = 15$
medium pizza = 20$
large pizza = 25$
pepperoni for small pizza(Y or N) = +2$
pepperoni for medium pizza(Y or N) = +3$
pepperoni for large pizza(Y or N) = +4$
Extra cheese for any size pizza(Y or N) =+ 1$'''

print("Welcome to python pizza delivery!")
pizza_size= input("What size pizza do you want? small, medium or large.")
if pizza_size == "small":
    bill = 15
elif pizza_size == "medium":
    bill = 20
elif pizza_size == "large":
    bill = 25
else:
    print("You are not order a pizza or you order a wrong size pizza")
pepperoni = input("Do you want pepperoni? Y or N.")
if pepperoni == "Y":
    if pizza_size == "small":
        bill += 2
    elif pizza_size == "medium":
        bill += 3
    elif pizza_size == "large":
        bill += 4
    else:
        print("You are not order a pizza or you order a wrong size pizza")
extra_cheese = input("Do you want extra cheese? Y or N.")
if extra_cheese == "Y":
    bill += 1
    # if pizza_size == "small":
    #     bill += 1
    # elif pizza_size == "medium":
    #     bill += 2
    # elif pizza_size == "large":
    #     bill += 3
    # else:
    #     print("You are order a wrong pizza size")
    print(f"Your final bill is ${bill}")