from turtle import Turtle, Screen
from paddles import Paddle
import time
from ball import Ball
from score import Score

# Game Constants
PADDLE_WALL_DISTANCE = 50
COLLISION_DISTANCE = 50
PADDLE_STEP = 130
PADDLE_BOUNDARY_OFFSET = 30
BALL_INITIAL_STEP = 4
BALL_ACCELERATION = 0.05
SCORE_Y_OFFSET = 120
GAME_SCORE_Y_OFFSET = 60

def main ():
    window = Screen()
    window.setup(width = 850, height = 500)
    width = window.window_width()/2
    height = window.window_height()/2
    window.bgcolor("black")
    window.tracer(0)

    r_paddle = Paddle((width-PADDLE_WALL_DISTANCE,0), height,PADDLE_STEP,PADDLE_BOUNDARY_OFFSET)
    l_paddle = Paddle((-width+PADDLE_WALL_DISTANCE,0),height,PADDLE_STEP,PADDLE_BOUNDARY_OFFSET)
    ball = Ball(BALL_INITIAL_STEP,height,width) #Ball object
    score = Score(height,SCORE_Y_OFFSET,GAME_SCORE_Y_OFFSET) #score object

    #key function control
    window.listen()
    window.onkey(r_paddle.move_up,"Up")
    window.onkey(r_paddle.move_down,"Down")
    window.onkey(l_paddle.move_up,"w")
    window.onkey(l_paddle.move_down,"s")

    def scoring_actions():
        """This function is responsible for the actions taken when one player scores a point
        It resets the step by which the ball moves
        It increases the serve count to handle the serve alteration"""
        ball.step = BALL_INITIAL_STEP
        ball.serve += 1

    while score.game_over():
        ball.move()
        score.update_scoreboard()

        if ball.xcor() > width:  # left paddle gains a point, the ball goes to the right paddle
            score.l_point()
            scoring_actions()
            ball.reposition()
        elif ball.xcor() < -width:  # right paddle gains a point, the ball goes to the left paddle
            score.r_point()
            scoring_actions()
            ball.reposition()

            """Standard Rule: The service alternates between players every two points until the end of the game.
            Deuce Rule (10-10):If the score reaches a tie of 10-10,
            the service alternates after every single point until a player leads by two.
             """

        if score.l_score == 10 and score.r_score == 10:
            if ball.serve == 1:
                ball.x_step *= -1
                ball.serve = 0

        else:
            # Standard Rule: The service alternates between players every two points until the end of the game.
            if ball.serve == 2:
                ball.x_step *= -1
                ball.serve = 0

        """The conditions are separated in two 'if blocks' for more control 
        and detecting which paddle the ball has the ball hit"""
        if ball.distance(r_paddle) < COLLISION_DISTANCE:
            ball.x_step = -abs(ball.step)
            ball.step += BALL_ACCELERATION

        if ball.distance(l_paddle) < COLLISION_DISTANCE:
            ball.x_step = abs(ball.step)
            ball.step += BALL_ACCELERATION

        window.update()
        time.sleep(.01)

    window.exitonclick()
if __name__ == "__main__":
    main()