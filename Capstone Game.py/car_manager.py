# from turtle import Turtle
# import random
# COLORS =["red", "green", "orange", "yellow","pink", "blue", "black"]
# MOVE_INCREMENT = 10
# STARTING_MOVE_DISTANCE = 5
# class CarManager:
#     def __init__(self):
#         self.all_cars = []
#     # create a another method
#     def create_car(self):
#         random_chance = random.randint(1, 6)
#         if random_chance == 1:
#             new_car = Turtle("square")
#             new_car.shapesize(stretch_wid=1, stretch_len=2)
#             new_car.penup()
#             new_car.color[random.color(COLORS)]
#             random_y = random.randint(-250, 250)
#             new_car.goto(300, random_y)
#             self.all_cars.append(new_car)
#     # create a new method
#     def move_cars(self):
#         for car in self.all_cars:
#             car.backward(STARTING_MOVE_DISTANCE)
#     # create a another method 
#     def level_up(self):
#         self.car_speed += MOVE_INCREMENT
            
from turtle import Turtle
import random

COLORS = ["red", "green", "orange", "yellow", "pink", "blue", "black"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10

class CarManager:
    def __init__(self):
        self.all_cars = []
        self.car_speed = STARTING_MOVE_DISTANCE

    def create_car(self):
        if random.randint(1, 6) == 1:
            new_car = Turtle("square")
            # The `shapesize` method in the Turtle graphics library is used to set the
            # stretching factors for the turtle's shape. It takes two arguments: `stretch_wid`
            # and `stretch_len`, which determine how much the turtle's shape will be stretched
            # in the width and length directions, respectively.
            new_car.shapesize(stretch_wid=1, stretch_len=2)
            new_car.penup()
            new_car.color(random.choice(COLORS))
            new_car.goto(300, random.randint(-250, 250))
            self.all_cars.append(new_car)

    def move_cars(self):
        for car in self.all_cars:
            # The `backward` method in the Turtle graphics library is used to move the turtle
            # backward by a specified distance. In the context of the `CarManager` class, the
            # `backward` method is used to move each car object in the opposite direction of its
            # current heading by the distance specified by the `self.car_speed` attribute. This
            # method is used to simulate the movement of cars in a game or simulation where the
            # cars move from right to left on the screen.
            car.backward(self.car_speed)

    def level_up(self):
        self.car_speed += MOVE_INCREMENT