from turtle import Turtle
import random



class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.shape('circle')
        self.shapesize(stretch_wid=1, stretch_len=1)
        self.penup()
        self.speed = 0.1
        self.x_pos = 0 # private variable, not accessible outside of class
        self.y_pos = 0 # protected variable (not accessible from anywhere except within the same file)
        # self.goto(random.randint(-300,300), random.randint(-430,430))
        self.x_move = 10
        self.y_move = 10
        self.movement_speed = 0.1
    
    def move(self):
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move
        self.goto(new_x, new_y)

        #         if new_x > 295:
        #             new_x -= 7
        #         elif new_x < -286:
        #                 new_x += 7

    def move_ball_y(self):
        self.y_move *= -1
        # self.x_move *= -1
    def move_ball_x(self):
        self.x_move *= -1
        self.movement_speed *= 0.99
        # if self.xcor() == 440 or self.xcor()  == 440:
        #     self.setheading(180 - self.heading())
        #     #            print(f"Heading is {self.heading()}, new heading will be {(180-self.heading()):.2}")
        # elif self.ycor() == 295 or self.ycor() == -295:
        #     self.setheading((180 + self.heading()))
        # #         if self.distance(285,-76)<9:
        #             print("You win!")
        #         print(f"Moving ball to {self.xcor()}, {self.ycor()} with speed: {self.speed}")

    def  reset_position(self):
        self.goto(0, 0)
        self.movement_speed = 0.1
        self.move_ball_x()