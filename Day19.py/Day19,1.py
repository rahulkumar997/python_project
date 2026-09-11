from turtle import Turtle, Screen
tim = Turtle()
screen = Screen()
tim.shape("turtle")
tim.color("red")
# Create a function
def move_forwards():
    tim.forward(10)
screen.listen()
screen.onkey(key="space", fun=move_forwards)
screen.exitonclick()
