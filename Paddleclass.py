from turtle import Turtle

# LEFT = (-450, 0)
# RIGHT = (450, 0)
class Paddle(Turtle):
    def __init__(self, position):
        super().__init__()
        # self.x = x
        self.shape("square")
        self.color('white')
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.penup()
        self.goto(position)

    # def paddle_position(self):
    #     self.my_padd.goto(LEFT)
    #     self.my_padd.goto(RIGHT)


    def move_up(self):
        new_y = self.ycor() + 20
        self.goto(self.xcor(), new_y)

    def move_down(self):
        new_y = self.ycor() - 20
        self.goto(self.xcor(), new_y)     