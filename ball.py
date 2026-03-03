from turtle import Turtle
#import random
import time

coordinates = [(0,0),(100,75),(200,150),(300,225),(400,300),(500,375),(600,450),(700,525),(780,580)]
class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.shapesize(1, 1)
        self.penup()
        self.goto(0,0)
        self.x_move = 10
        self.y_move = 10
        self.increase_speed = 0.1

    def move(self):
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move
        self.goto(new_x, new_y)

    def bounce_y(self):
        #detect collision
        self.y_move *= -1
       # self.goto(new_x, new_y)
    def bounce_x(self):
        #detect collision
        self.x_move *= -1
        self.increase_speed *= 0.8

    def reset_pos(self):
        self.goto(0, 0)
        self.increase_speed = 0.1
        self.bounce_x()



