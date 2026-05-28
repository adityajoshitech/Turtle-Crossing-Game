import random
from turtle import Turtle

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10


class CarManager(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("square")
        self.shapesize(stretch_wid=1,stretch_len=2)
        self.penup()
        self.color(random.choice(COLORS))
        self.y_cor=random.randint(-240,240)
        self.goto(300,self.y_cor)

    def start_moving(self):
        self.goto(self.xcor()-STARTING_MOVE_DISTANCE,self.y_cor)