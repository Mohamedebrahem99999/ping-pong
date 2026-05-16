from turtle import Turtle, Screen
class Score(Turtle):
    def __init__(self,height,score_y_offset,game_over_y_offset):
        super().__init__()
        self.r_score = 0
        self.l_score = 0
        self.r_games = 0
        self.l_games = 0
        self.score_y_offset = score_y_offset
        self.game_over_y_offset = game_over_y_offset
        self.height = height
        self.penup()
        self.hideturtle()
        self.color("yellow")
        self.game = 1
        self.update_scoreboard()

    def update_scoreboard(self):
        """This function shows the scoreboard match"""
        self.process_game_end()
        self.clear()
        self.goto(0, self.height - self.score_y_offset)
        self.write(f"{self.l_score} - {self.r_score}", align="center", font=("Arial", 30, "normal"))
        self.goto(self.xcor(), self.ycor() + self.game_over_y_offset)
        self.write(f"game: {self.l_games} - {self.r_games}", align="center", font=("Arial", 20, "normal"))

    def l_point(self):
        """increases the left player's score"""
        self.l_score += 1
    def r_point(self):
        """increases the right player's score"""
        self.r_score += 1

    def process_game_end (self) :
        """
    Evaluates the current score to determine if the game has ended.
    Rules Applied:
    1. Short Format: The game is played to 5 points (instead of 11).
    2. Win Condition: A player wins the game by reaching 5 points.
    3. Deuce Rule: If the score is tied at 4-4, a player must win by a 2-point lead.
    4. Match Structure: Match Format: Best of Five: The first player to win 3 games wins the match
    """
        if self.l_score >= 5 and self.l_score - self.r_score >= 2:
            self.l_games += 1
            self.reset_score()

        elif self.r_score >= 5 and self.r_score - self.l_score >=2:
            self.r_games += 1
            self.reset_score()

    def reset_score(self):
        """This function resets the score of each player when the game ends"""
        self.l_score = 0
        self.r_score = 0

    def game_over(self):
        """This function declares game over
        The rule says: The game is played to 5 points (instead of 11).
         Returns: bool: True if the game is over, False otherwise."""
        if self.l_games == 3:
            return False
        elif self.r_games == 3:
            return False
        return True