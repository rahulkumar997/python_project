# from scoreboard import Scoreboard
from turtle import Turtle
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.color("white")
        self.penup()
        self.goto(0, 270)
        self.hideturtle()
        self.update_scoreboard()
    # create a new method class
    def update_scoreboard(self):
        self.write(f"score = {self.score}", align="center", font= ("Areal", 24, "normal"))
    # create a new method (Reset method)
    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score
        self.score =0
        self.update_scoreboard()
    # create a new method
    # def game_over(self):
    #     self.goto(0, 0)
    #     self.write(f"GAME OVER", align="center", font= ("Areal", 24, "normal"))
    # Create a another method
    def increases_score(self):
        self.score += 1
        self.clear()
        self.update_scoreboard()