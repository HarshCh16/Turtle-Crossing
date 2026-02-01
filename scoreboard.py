FONT = ("Courier", 24, "normal")
LEVEL = 1

from turtle import Turtle


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.goto(-280,260)
        self.write(f"LEVEL : {LEVEL}" , font= FONT)

    def update(self):
        global LEVEL
        self.clear()
        LEVEL += 1
        self.write(f"LEVEL : {LEVEL}" , font= FONT)

    def game_over(self):
        self.goto(0,0)
        self.hideturtle()
        self.penup()
        self.write("GAME OVER" , align= "center" , font= FONT)
