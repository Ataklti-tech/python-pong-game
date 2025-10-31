from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.left_score = 0
        self.right_score = 0
        self.update_score()
        
        
        # update score
    def update_score(self):
        self.clear()
        self.goto(-50, 230)
        self.write(self.left_score, align = "center", font=("courier", 45, "bold"))
        self.goto(50, 230)
        self.write(self.right_score, align = "center", font=("courier", 45, "bold"))

    def increase_l_score(self):
        self.left_score += 1
        self.update_score()

    def increase_r_score(self):
        self.right_score += 1
        self.update_score()    

    #     #             print('Left')
    #     #            if (self.xcor()>=-179 and self.ycor()==-60 or self.xcor()<=-
    #     #                 return True
    #     #         self.onkeypress(increase_r_score,"Right")
    #     #        self.onkeypress(increase_l_score,'Up')
        