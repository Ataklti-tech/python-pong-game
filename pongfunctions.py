UP = 90
DOWN = 270
class movements:
     
    def snake_up(self):
            if self.head.heading() != DOWN:
                self.head.setheading(UP)
            # self.segments[0].setheading(90)
    def snake_down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)
        # self.segments[0].setheading(270)
