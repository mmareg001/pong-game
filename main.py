#pong game
"""
steps to complete the game:
1. create screen
2. create and move paddle
3. create another paddle on the opposite side
4. create the ball and make it move
5. detect collision with ball and bounce
6. detect collision with paddle
7. detect when paddle misses
8. keep score
"""

from turtle import Turtle, Screen
from paddle import Paddle
from ball import Ball
from scoreboard import ScoreBoard
import time
#step 1: create screen
screen = Screen()
screen.setup(800, 600)
screen.bgcolor("black")
screen.title("Pong Game")
screen.tracer(0)

r_paddle = Paddle((350,0))
l_paddle = Paddle((-350, 0))
ball = Ball()
scoreboard = ScoreBoard()



screen.listen()
screen.onkey(r_paddle.up, "Up")
screen.onkey(r_paddle.down, "Down")
screen.onkey(l_paddle.up, "w")
screen.onkey(l_paddle.down, "s")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    ball.move()
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    #detect collision with paddles
    ball_caught = False
    if (ball.distance(r_paddle) < 40 and ball.xcor() > 320) or (ball.distance(l_paddle) < 40 and ball.xcor() < -320):
        ball.bounce_x()
        ball_caught = True

 #   else:
     #   ball.goto(0,0)

    #when right player misses
    if ball.xcor() > 380 and not ball_caught:
        ball.reset_pos()
        scoreboard.l_point()

    #when left player misses
    if ball.xcor() < -380 and not ball_caught:
        ball.reset_pos()
        scoreboard.r_point()



#detect collison with wall - top and bottom ball

screen.exitonclick()