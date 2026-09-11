from turtle import Turtle
import random
# Create a class
class Food(Turtle):
    def __init__(self):
        # we can use inheritance class
        super().__init__()
        # Decide the shape of food
        self.shape("circle")
        self.penup()
        self.shapesize(stretch_len= 0.5, stretch_wid= 0.5)
        self.color("red")
        self.speed("fastest")
        self.refresh()
    # create a new method
    def refresh(self):
        random_x = random.randint(-280, 280)
        random_y = random.randint(-280, 280)
        self.goto(random_x, random_y)