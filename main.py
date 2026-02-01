from turtle import Screen , Turtle
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard
import time

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(player.move , "Up")

game_is_on = True

while game_is_on:
    time.sleep(0.1)
    screen.update()

    car_manager.generate_car()
    car_manager.move_car()

    #Detect if player crosses the finish line which is at y = 280

    if player.ycor() > 280:
        car_manager.increase_level()
        player.reset_player()
        scoreboard.update()

    # Detect if turtle hits one of the car
    
    for car in car_manager.all_cars:
        if player.distance(car)<25:
            scoreboard.game_over()
            game_is_on = False


screen.exitonclick()