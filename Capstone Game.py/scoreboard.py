# from turtle import Turtle
# FONT = ("courier", 24, "normal")
# class Scoreboard(Turtle):
#     def __init__(self):
#         super().__init__()
#         self.level = 1
#         # The `hideturtle()` method is a method in the Turtle graphics library in Python that
#         # hides the turtle cursor on the screen. This method is used to make the turtle cursor
#         # invisible while still allowing it to move and draw on the screen.
#         self.hideturtle()
#         # The `penup()` method in the Turtle graphics library in Python is used to lift the pen
#         # off the drawing surface. When the pen is up, the turtle can move to a new location
#         # without drawing a line. This is useful when you want to move the turtle to a different
#         # position without leaving a trail behind.
#         self.penup()
#         # The `goto` method in the Turtle graphics library in Python is used to move the turtle
#         # to a specific position on the screen. In the provided code snippet, `self.goto(-280,
#         # 280)` is moving the turtle to the coordinates (-280, 280) on the screen. This means
#         # that the turtle will be positioned at the point (-280, 280) without drawing a line as
#         # the pen is up (due to the `penup()` method being called earlier).
#         self.goto(-280, 280)
#         # The `write` method in the Turtle graphics library in Python is used to display text on
#         # the screen at the current position of the turtle. In the provided code snippet,
#         # `self.write(f"level:{self.level}", align="left", font=FONT)` is displaying the text
#         # "level:1" at the position where the turtle is currently located. The `align="left"`
#         # parameter specifies that the text should be aligned to the left of the turtle's
#         # position, and the `font=FONT` parameter specifies the font style to be used for the
#         # text.
#         self.write(f"level:{self.level}", align="left", font=FONT)
#         # create a another method
#     def update_scoreboard(self):
#         self.clear()
#         self.write(f"level:{self.level}", align="left", font=FONT)
#     def increase_level(self):
#         self.level += 1
#     # Create a another method
#     def game_over(self):
#         self.write(f"GAME OVER" , align="center",font = FONT)
from turtle import Turtle

FONT = ("courier", 24, "normal")

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.level = 1
        self.hideturtle()
        self.penup()
        self.goto(-280, 260)
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(f"Level: {self.level}", align="left", font=FONT)

    def increase_level(self):
        self.level += 1

    def game_over(self):
        self.goto(0, 0)
        self.write("GAME OVER", align="center", font=FONT)