# from turtle import Turtle, Screen
# tim = Turtle()
# screen = Screen()
# # Create a function
# def move_forwards():
#     tim.forward(10)
# screen.listen()
# screen.onkey(key="W", fun= move_forwards)
# def move_backward():
#     tim.backward(10)
# screen.listen()
# screen.onkey(key="S", fun= move_backward)
# def counter_clockwise():
#     tim.clockwise()
# screen.listen()
# screen.onkey(key="A", fun= counter_clockwise)
# def clockwise():
#     tim.clockwise()
# screen.listen()
# screen.onkey(key="D", fun=clockwise)
# def clear_drawing():
#     tim.clear_drawing()
# screen.listen()
# screen.onkey(key="", fun=clear_drawing)
# screen.exitonclick()
from turtle import Turtle, Screen
tim = Turtle()
screen = Screen()
def move_forwards():
    tim.forward(10)
def move_backwards():
    tim.backward(10)
def turn_left():
    tim.left(10)
def turn_right():
    tim.right(10)
def clear_drawing():
    tim.clear()
    tim.penup()
    tim.home()
    tim.pendown()

# Listen once
screen.listen()

# Key bindings
screen.onkey(move_forwards, "w")
screen.onkey(move_backwards, "s")
screen.onkey(turn_left, "a")
screen.onkey(turn_right, "d")
screen.onkey(clear_drawing, "c")  # press 'c' to clear

screen.exitonclick()