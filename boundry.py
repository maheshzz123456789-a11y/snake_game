from turtle import *

class Boundry(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.hideturtle()
        self.pensize(20)
        self.goto(305,305)
        self.setheading(270)
        self.pendown()
        self.forward(610)
        self.setheading(180)
        self.forward(610)
        self.setheading(90)
        self.forward(610)
        self.setheading(0)
        self.forward(610)