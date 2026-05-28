from turtle import Turtle
import car_manager

FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.level=1
        self.penup()
        self.hideturtle()
        self.color("black")
        self.goto(-295,265)
        self.write_score()

    def write_score(self):
        self.clear()
        self.write(font=FONT,align="left",arg=f"Level:{self.level}")

    def increase_level(self):
        self.level+=1
        car_manager.STARTING_MOVE_DISTANCE+=car_manager.MOVE_INCREMENT
        self.write_score()

    def game_over(self):
        self.goto(0,0)
        self.write(arg="GAME OVER",font=FONT,align="center")