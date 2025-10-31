from turtle import Turtle, Screen
# from pongfunctions import movements
from Paddleclass import Paddle
from Pongball import Ball
from Pongscoreboard import Scoreboard
import time

my_padd = Turtle()

screen = Screen()

screen.setup(width=1000, height=600)
screen.bgcolor('black')
screen.title("Pong")
screen.tracer(0)

# player_one = Paddle((350, 0)) # player one paddle
# player_two = Paddle((-350, 0), 'r')   # player two paddle
# rightpaddle and leftpaddle are functions representing the two paddles
rightpaddle = Paddle((450, 0))
leftpaddle = Paddle((-450, 0))


myball = Ball()
scoreboard = Scoreboard()
myball.move()
# Paddleclass = Paddle()


# my_padd = Turtle("square")
# my_padd.color('white')
# my_padd.shapesize(stretch_wid=5, stretch_len=1)
# my_padd.penup()
# my_padd.goto(450, 0)


# def move_up():
#     new_y = my_padd.ycor() + 20
#     my_padd.goto(my_padd.xcor(), new_y)

# def move_down():
#     new_y = my_padd.ycor() - 20
#     my_padd.goto(my_padd.xcor(), new_y) 

screen.listen()

screen.onkeypress(rightpaddle.move_up, "Up")
screen.onkeypress(rightpaddle.move_down,"Down")
screen.onkeypress(leftpaddle.move_up, "w")
screen.onkeypress(leftpaddle.move_down,"s")




game_is_on = True
while game_is_on:
    time.sleep(myball.movement_speed)
    screen.update()
    myball.move()
    
    # detect collision with the wall
    if myball.ycor() > 280 or myball.ycor() < -280:
        myball.move_ball_y()
    # elif my
    if myball.distance(rightpaddle) < 40 and myball.xcor() > 420 or myball.distance(leftpaddle) < 40  and myball.xcor() < -420:
        myball.move_ball_x()

    
    # detect when the rightpaddle missus
    if myball.xcor() > 499:
        myball.reset_position()
        scoreboard.increase_l_score()

    #detect when the leftpaddle misses
    if myball.xcor() <-490:
        myball.reset_position()
        scoreboard.increase_r_score()

        
        

   


screen.exitonclick()