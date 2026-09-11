# if Else - statement
# print("Welcome to Election commission of India")
# age = int(input("What is your age?"))
# if age >= 18:
#     print("You are eligible to the vote")
# else:
#     print("you are not eligible to the vote")
# Print the even or odd number
# number = int(input("Enter a Number:"))
# if number % 2 == 0:
#     print("The Number is Even Number")
# else:
#     print("Odd Number")
# Nested(if/else) statement
height = float(input("Enter your Height in m:"))
# weight = float(input("enter your weight in kg:"))
if height >= 120:
    print("You are tall enough to ride the rollercoaster")
    age = int(input("What is your age?"))
    if age >= 12:
        bill = 5
        print("please pay $7")
    elif age >= 18:
        bill = 7
        print("please pay 10$")
    elif age >= 25:
        bill = 12
        print("please pay $15")
    else:
        bill = 20
        print("please pay $12")
    want_photo = input("Do you want a photo taken? Y or N.")
    if want_photo == "Y":
        bill += 3
        print(f"Your final bill is ${bill}")
        
else:
    print("sorry you are not tall enough to ride the rollercaster")


