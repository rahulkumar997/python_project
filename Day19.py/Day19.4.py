# from turtle import Turtle, Screen
# import random
# is_race_on = False
# screen = Screen()
# screen.setup(width=500, height=400)

# user_bet = screen.textinput(
#     title="Make your bet",
#     prompt="Which turtle will win the race? Enter a color: "
# )

# colors = ["red", "orange", "yellow", "green", "blue", "purple"]
# y_positions = [-70, -40, -10, 20, 50, 80]

# all_turtles = []

# # Create turtles and store them
# for turtle_index in range(6):
#     new_turtle = Turtle(shape="turtle")
#     new_turtle.color(colors[turtle_index])
#     new_turtle.penup()
#     new_turtle.goto(x=-230, y=y_positions[turtle_index])
#     all_turtles.append(new_turtle)

#     all_turtles.append(new_turtle)  # IMPORTANT
# if user_bet:
#     is_race_on = True
# while is_race_on:
#     for turtle in all_turtles:
#         if turtle.xcor() > 230:
#             is_race_on = False
#             winning_color = turtle.pencolor()
#             if winning_color == user_bet:
#                 print(f"you have won the {winning_color} turtle is  winner!")
#             else:
#                 print(f"you have lost the {winning_color} turtle is winner!")
#     rand_distance = random.randint(0, 10)
#     turtle.forward(rand_distance)

# screen.exitonclick()
from turtle import Turtle, Screen
import random

is_race_on = False
screen = Screen()
screen.setup(width=500, height=400)

user_bet = screen.textinput(
    title="Make your bet",
    prompt="Which turtle will win the race? Enter a color: "
)

colors = ["red", "orange", "yellow", "green", "blue", "purple"]
y_positions = [-70, -40, -10, 20, 50, 80]

all_turtles = []

# Create turtles
for turtle_index in range(6):
    new_turtle = Turtle(shape="turtle")
    new_turtle.color(colors[turtle_index])
    new_turtle.penup()
    new_turtle.goto(x=-230, y=y_positions[turtle_index])
    all_turtles.append(new_turtle)

if user_bet:
    is_race_on = True

while is_race_on:
    for turtle in all_turtles:
        # Check winner
        if turtle.xcor() > 230:
            is_race_on = False
            winning_color = turtle.pencolor()
            if winning_color == user_bet:
                print(f"You have won! The {winning_color} turtle is the winner!")
            else:
                print(f"You lost! The {winning_color} turtle is the winner!")

        # Move turtle
        rand_distance = random.randint(0, 10)
        turtle.forward(rand_distance)

screen.exitonclick()