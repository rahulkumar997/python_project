from turtle import Turtle, Screen

tim = Turtle()
screen = Screen()

# Move turtle to wherever you click
def move_to_click(x, y):
    tim.goto(x, y)

# Clear screen
def clear_drawing():
    tim.clear()
    tim.penup()
    tim.home()
    tim.pendown()

# Mouse click binding
screen.onclick(move_to_click)

# Optional: press 'c' to clear
screen.listen()
screen.onkey(clear_drawing, "c")

screen.exitonclick()