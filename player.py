STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 10
FINISH_LINE_Y = 280

from turtle import Turtle

class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.shape("turtle")
        self.setheading(90)
        self.reset_player()

    def move(self):
        self.goto(0 , self.ycor()+10)

    def reset_player(self):
        self.goto(STARTING_POSITION)