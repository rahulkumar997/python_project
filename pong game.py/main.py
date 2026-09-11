# Pong game
# from turtle import Turtle, Screen
# from paddle import Paddle
# from ball import Ball
# from scoreboard import Scoreboard
# import time
# import random
# # call the screen function
# screen = Screen()
# # setup the background color
# screen.bgcolor("black")
# # setup the size of screen
# screen.setup(width=800, height=800)
# # setup the title of the game
# screen.title("Pong Game")
# screen.tracer()
# l_paddle = (350, 0)
# r_paddle = (-350, 0)
# ball = Ball()
# screen.listen()
# scoreboard = Scoreboard()
# screen.onkey(r_paddle.go_up, "up")
# screen.onkey(r_paddle.go_down, "down")
# screen.onkey(l_paddle.go_up, "w")
# screen.onkey(l_paddle.go_down, "s")
# game_is_on = True
# while game_is_on:
#     time.sleep(ball.move_speed)
#     screen.update()
#     ball.move()
#     # detect collision with wall and bounce
#     if ball.ycor() > 280 or ball.y.cor() < -280:
#         ball.bounce_y()
#     # Detect the collison with paddle
#     if ball.distance(r_paddle) < 50 and ball.xcor() > 340 or ball.distance(l_paddle) < 50 and ball.xcor() <- 340:
#         ball.bounce_x()
#     # Detect the paddle misses
#     if ball.xcor() > 380:
#         ball.reset_position()
#         scoreboard.l_point()
#     if ball.xcor() > -380:
#         ball.reset_position()
#         scoreboard.r_point()
    
# # How to exit the screen
# screen.exitonclick()
from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time

screen = Screen()
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.title("Pong Game")
screen.tracer(0)

# Create paddles
r_paddle = Paddle((350, 0))
l_paddle = Paddle((-350, 0))

ball = Ball()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(r_paddle.go_up, "Up")
screen.onkey(r_paddle.go_down, "Down")
screen.onkey(l_paddle.go_up, "w")
screen.onkey(l_paddle.go_down, "s")

game_is_on = True
while game_is_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()

    # Wall collision
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    # Paddle collision
    if (ball.distance(r_paddle) < 50 and ball.xcor() > 320) or \
    (ball.distance(l_paddle) < 50 and ball.xcor() < -320):
        ball.bounce_x()

    # Right miss
    if ball.xcor() > 380:
        ball.reset_position()
        scoreboard.l_point()

    # Left miss
    if ball.xcor() < -380:
        ball.reset_position()
        scoreboard.r_point()

screen.exitonclick()