# The Player class in this Python code defines a turtle object that can move up, return to the
# starting position, and check if it has reached the finish line.
# from turtle import Turtle
# STARTING_POSITION = (0, -280)
# MOVE_DISTANCE = 10
# FINISH_LINE_Y = 280
# class Player(Turtle):
#     def __init__(self):
#         super().__init__()
#         self.penup()
#         self.goto(STARTING_POSITION)
#         self.setheading(90)
#     # create another method
#     def go_up(self):
#         self.forward(MOVE_DISTANCE)
#     # def go_down(self):
#     #     self.backward(MOVE_DISTANCE)
#     # Create a another method for go_to_start method
#     def go_to_start(self):
#         self.goto(STARTING_POSITION)
#     # create a another method for finish line
#     def is_at_finish_line(self):
#         if self.ycor() > FINISH_LINE_Y:
#             return True
#         else:
#             return False
from turtle import Turtle

STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 10
FINISH_LINE_Y = 280

from turtle import Turtle

STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 10
FINISH_LINE_Y = 280

class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.goto(STARTING_POSITION)
        self.shape("turtle")
        self.color("red")
        self.setheading(90)

    def go_up(self):
        self.forward(MOVE_DISTANCE)

    def go_down(self):
        self.backward(MOVE_DISTANCE)

    def go_to_start(self):
        self.goto(STARTING_POSITION)

    def is_at_finish_line(self):
        return self.ycor() > FINISH_LINE_Y