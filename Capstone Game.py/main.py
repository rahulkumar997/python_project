# from turtle import Turtle, Screen
# from player import Player
# from car_manager import CarManager
# from scoreboard import ScoreBoard
# import time
# from turtle import Turtle, Screen
# from player import Player
# from car_manager import CarManager
# from scoreboard import Scoreboard
# import random
# import time
# The `screen` object is creating the game window where the game will be displayed. It sets up the
# screen with a white background color, a size of 600x600 pixels, and disables automatic screen
# updates using `screen.tracer(0)`. It also listens for key inputs from the player using
# `screen.listen()` and sets up event handlers for the "up" and "down" arrow keys to control the
# player's movement. The game loop then runs continuously, updating the screen, creating and moving
# cars, checking for collisions, and handling game logic until the game ends.
# screen = Screen()
# t = Turtle()
# t.shape("turtle")
# t.color("red")
# screen.bgcolor("white")
# The `setup` method in the provided Python code snippet is used to configure the initial size
# of the game window displayed on the screen. In this case, `screen.setup(width=600,
# height=600)` is setting up the screen dimensions to be 600 pixels in width and 600 pixels in
# height. This method is responsible for defining the initial size of the game window where the
# game graphics and elements will be displayed.
# screen.setup(width = 600, height=600)
# The `tracer` method in the Turtle graphics library is used to control the screen update
# behavior. When `screen.tracer(0)` is called with a parameter of 0, it disables automatic
# screen updates. This means that the screen will not automatically refresh after each drawing
# operation, allowing you to update the screen manually when needed. This can help improve
# performance by reducing flickering and improving the overall appearance of the game or
# animation.
# screen.tracer(0)
# player = Player()
# car_manager = CarManager()
# scoreboard = Scoreboard()
#respond to key events. In the provided Python code snippet, `screen.listen()` is used to
#enable the screen to listen for key inputs from the player. This allows the game to respond
#to key presses, such as the "up" and "down" arrow keys that control the player's movement in
#the game.
#The `listen()` method in the Turtle graphics library sets up the screen to listen for and
#The `listen()` method in the Turtle graphics library sets up the screen to listen for and
# screen.listen()
#The `onkey` method in the Turtle graphics library is used to set up an event handler that
#listens for a specific key press from the player. In the provided Python code snippet,
#`screen.onkey(player.go_up, "up")` and `screen.onkey(player.go_down, "down")` are setting up
#event handlers for the "up" and "down" arrow keys respectively.
# screen.onkey(player.go_up, "up")
# screen.onkey(player.go_down, "down")
# screen.title("Capstone Game")
# game_is_on = True
# while game_is_on:
#     time.sleep(0.1)
#     screen.update()
#     car_manager.create_car()
#     car_manager.move_car()
#     # Detect the collision with the car
#     for car in car_manager.all_cars:
#         if car.distance(player) < 20:
#             game_is_on = False
#             scoreboard.game_over()
#             # Detect the crossing successful
#     if player.is_at_finish_line():
#             player.go_to_start()
#             car_manager.level_up()
#             scoreboard.increase_level()
# screen.exitonclick()
from turtle import Turtle, Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard
import random
import time
# The `screen` object is creating the game window where the game will be displayed. It sets up the
# screen with a white background color, a size of 600x600 pixels, and disables automatic screen
# updates using `screen.tracer(0)`. It also listens for key inputs from the player using
# `screen.listen()` and sets up event handlers for the "up" and "down" arrow keys to control the
# player's movement. The game loop then runs continuously, updating the screen, creating and moving
# cars, checking for collisions, and handling game logic until the game ends.
screen = Screen()
# t = Turtle()
# t.shape("turtle")
# t.color("red")
screen.bgcolor("white")
#The `setup` method in the provided Python code snippet is used to configure the initial size
#of the game window displayed on the screen. In this case, `screen.setup(width=600,
#height=600)` is setting up the screen dimensions to be 600 pixels in width and 600 pixels in
#height. This method is responsible for defining the initial size of the game window where the
#game graphics and elements will be displayed.
screen.setup(width=600, height=600)
# The `tracer` method in the Turtle graphics library is used to control the screen update
# behavior. When `screen.tracer(0)` is called with a parameter of 0, it disables automatic
# screen updates. This means that the screen will not automatically refresh after each drawing
# operation, allowing you to update the screen manually when needed. This can help improve
# performance by reducing flickering and improving the overall appearance of the game or
# animation.
screen.tracer(0)
player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()
screen.listen()
screen.onkey(player.go_up, "Up")
screen.onkey(player.go_down, "Down")

screen.title("Capstone Game")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()

    car_manager.create_car()
    car_manager.move_cars()

    # Detect collision
    for car in car_manager.all_cars:
        if car.distance(player) < 20:
            game_is_on = False
            scoreboard.game_over()

    # Detect finish line
    if player.is_at_finish_line():
        player.go_to_start()
        car_manager.level_up()
        scoreboard.increase_level()
        scoreboard.update_scoreboard()
screen.exitonclick()