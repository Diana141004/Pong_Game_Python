from turtle import Turtle,Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Score
import time

SLEEP = 0.01

screen = Screen()
screen.setup(width=800,height=600)
screen.bgcolor("black")
screen.title("Pong Game")
screen.tracer(0)

r_paddle = Paddle((350,0))
l_paddle = Paddle((-350,0))
ball = Ball()
score = Score()
screen.update()


screen.listen()
screen.onkey(r_paddle.go_up,"Up")
screen.onkey(r_paddle.go_down,"Down")
screen.onkey(l_paddle.go_up,"w")
screen.onkey(l_paddle.go_down,"s")

game_is_on=True
while game_is_on:
    time.sleep(SLEEP)
    ball.move()
    screen.update()

    #detect collision with roof
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    #detect collision with paddle
    if ball.distance(r_paddle) < 50 and ball.xcor() > 320 or ball.distance(l_paddle) < 50 and ball.xcor() <-320:
        ball.bounce_x()
        SLEEP *= 0.7

    #Detect r paddle misses
    if ball.xcor() > 380:
        ball.refresh()
        SLEEP = 0.01
        score.l_point()
        screen.update()
        time.sleep(1)

    # Detect l paddle misses
    if ball.xcor() < -380:
        ball.refresh()
        SLEEP = 0.01
        score.r_point()
        screen.update()
        time.sleep(1)


screen.exitonclick()
