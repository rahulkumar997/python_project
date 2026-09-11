from turtle import Turtle, Screen
import random
# First of i will call a class function
class TurtleRacer:
    def __init__(self, color, y_position):
        self.turtle = Turtle(shape="turtle")
        self.turtle.color(color)
        self.turtle.penup()
        self.turtle.goto( x = -230, y=y_position)
    # Create a another function
    def move(self):
        rand_distance = random.randint(0, 10)
        self.turtle.forward(rand_distance)
    # Call a another func
    def get_x(self):
        return self.turtle.xcor()
    # create a another function
    def get_color(self):
        return self.turtle.pencolor()
# Now againe create a class
class TurtleRace:
    def __init__(self):
        self.screen = Screen()
        self.screen.setup(width=500, height=400)

        self.colors = ["red", "orange", "yellow", "green", "blue", "purple"]
        self.y_positions = [-70, -40, -10, 20, 50, 80]

        self.racers = []
        self.is_race_on = False

    def setup_race(self):
        user_bet = self.screen.textinput(
            title="Make your bet",
            prompt="Which turtle will win the race? Enter a color: "
        )

        for i in range(6):
            racer = TurtleRacer(self.colors[i], self.y_positions[i])
            self.racers.append(racer)

        if user_bet:
            self.is_race_on = True

        return user_bet

    def start_race(self, user_bet):
        while self.is_race_on:
            for racer in self.racers:
                racer.move()

                if racer.get_x() > 230:
                    self.is_race_on = False
                    winning_color = racer.get_color()

                    if winning_color == user_bet:
                        print(f"You won! The {winning_color} turtle is the winner!")
                    else:
                        print(f"You lost! The {winning_color} turtle is the winner!")

    def run(self):
        user_bet = self.setup_race()
        self.start_race(user_bet)
        self.screen.exitonclick()


# Run the game
race = TurtleRace()
race.run()    
    