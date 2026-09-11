# Create a Snake class
# from turtle import Turtle
# STARTING_POSITION = [(0, 0), (-20, 0), (-40, 0)]
# MOVE_DISTANCE = 20
# UP = 90
# DOWN = 270
# LEFT = 180
# RIGHT = 0
# # Create a snake class
# class Snake:
#     def __init__(self):
#         self.segments = []
#         self.create_snake()
#         self.head = self.segments[0]
#     def create_snake(self):
#         for position in STARTING_POSITION:
#             new_segment = Turtle(shape="square")   # correct shape
#             new_segment.color("white")             # set color properly
#             new_segment.penup()                   # avoid drawing lines
#             new_segment.goto(position)            # set position
#             self.segments.append(new_segment)
#     # Create a another function Method
#     def move(self):
#         for seg_num in range(len(self.segments) -1, 0, -1):
#             new_x = self.segments[seg_num - 1].xcor()
#             new_y = self.segments[seg_num - 1].ycor()
#             self.segments[seg_num].goto(new_x, new_y)
#         self.segments[0].forward(MOVE_DISTANCE)
#     # Create a another class
#     def up(self):
#         if self.head.heading() != DOWN:
#             self.head.setheading(UP)
#     def down(self):
#         if self.head.heading() != UP:
#             self.down.setheading(DOWN)
#     def left(self):
#         if self.head.heading() != RIGHT:
#             self.left.setheading(LEFT)
#     def right(self):
#         if self.head.heading() != LEFT:
#             self.right.setheading(RIGHT)
from turtle import Turtle
# these are coordinate of inside the screen
STARTING_POSITION = [(0, 0), (-20, 0), (-40, 0)]
MOVE_DISTANCE = 20
# Move position 20 for each position for (left/right)
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0
class Snake:
    def __init__(self):
        self.segments = []          
        self.create_snake()
        self.head = self.segments[0]

    def create_snake(self):
        for position in STARTING_POSITION:
            self.add_segment(position)
    # Create a new method
    def add_segment(self,position):
        new_segment = Turtle(shape="square")
        new_segment.color("white")
        new_segment.penup()
        new_segment.goto(position)
        self.segments.append(new_segment)
    # create a another method
    def reset(self):
        for seg in self.segments:
            seg.goto(1000, 1000)
        self.segment.clear()
        self.create_snake()
        self.head = self.segments[0]
    # create a new method
    def extend(self):
        self.add_segment(self.segments[-1].position())
    def move(self):
        for seg_num in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[seg_num - 1].xcor()
            new_y = self.segments[seg_num - 1].ycor()
            self.segments[seg_num].goto(new_x, new_y)

        self.head.forward(MOVE_DISTANCE)   
    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)   

    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)   
    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)  