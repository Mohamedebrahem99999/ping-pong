from turtle import Turtle

class Paddle(Turtle):
    def __init__(self,position,height,step,boundary_offset):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.height = height
        self.step = step
        self.boundary_offset = boundary_offset
        self.shapesize(stretch_wid = 5, stretch_len = 1)
        self.position = position
        self.penup()
        self.goto(self.position)

    def move_up(self):
        """This function is responsible for moving the paddles up without exiting the screen"""
        if self.ycor() < self.height:
            self.goto(self.xcor(), self.ycor() + self.step)

    def move_down(self):
        """This function is responsible for moving the paddles down without exiting the screen"""
        if self.ycor() > -self.height + self.boundary_offset:
            self.goto(self.xcor(),self.ycor()-self.step)