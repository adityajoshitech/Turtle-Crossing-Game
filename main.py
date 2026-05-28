import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
player=Player()
screen.listen()
screen.onkey(player.move,"Up")
cars=[]
car_launch_delay=0
scoreboard=Scoreboard()

game_is_on = True
while game_is_on:
    car_index=[]
    screen.update()
    time.sleep(0.1)
    car_launch_delay+=1
    if car_launch_delay%6==0:
        car_manager=CarManager()
        cars.append(car_manager)
    for car in range(len(cars)):
        cars[car].start_moving()
        if player.distance(cars[car])<20:
            game_is_on=False
            scoreboard.game_over()
        if cars[car].xcor()<-300:
            car_index.append(car)
            cars[car].hideturtle()
    for car in car_index:
        del cars[car]

    if player.ycor()>280:
        scoreboard.increase_level()
        player.reset_position()

screen.exitonclick()