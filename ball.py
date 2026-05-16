from turtle import Turtle, Screen

class Ball(Turtle):
    def __init__(self,step,height,width):
        super().__init__()
        self.step = step
        self.x_step = step
        self.y_step = step
        self.height = height
        self.width = width
        self.shape("circle")
        self.color("red")
        self.penup()
        self.serve = 0

    def move(self):
        """The movement logic and mechanism is as follows:
        the ball reflects if it collided the walls or the paddles, and goes to the other"""
        self.goto(self.xcor() + self.x_step , self.ycor() + self.y_step )
        #If the ball collided the upper or lower walls, it would reflect
        if self.ycor() > self.height:
            self.y_step = -self.step
        if self.ycor() < -self.height:
            self.y_step = self.step

    def reposition(self):
        """After scoring a goal, this function moves the ball to the opposite side"""
        self.hideturtle()
        self.goto(0, 0)
        self.showturtle()