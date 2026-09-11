# import the turtle modules
from turtle import Turtle, Screen
# Timmy_the_turtle is the variable to store the data inside the variable
timmy_the_turtle = Turtle
# How to change the shape of the turtle
timmy_the_turtle.shape('turtle')
from turtle import Turtle,Screen
timmy_the_turtle = Turtle()
# How to change the shape
timmy_the_turtle.shape("turtle")
# change the color of the turtle
timmy_the_turtle.color("red")
# Send the turtle forward 100 steps:
# timmy_the_turtle.forward(100)
# # send the turtle left from 90 steps
# timmy_the_turtle.left(90)
# timmy_the_turtle.forward(100)
# timmy_the_turtle.left(90)
# timmy_the_turtle.forward(100)
# timmy_the_turtle.left(90)
# timmy_the_turtle.forward(100)
# using the for loop
for _ in range (4):
    timmy_the_turtle.forward(100)
    timmy_the_turtle.left(90)
screen = Screen()
screen.exitonclick()