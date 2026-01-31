from turtle import Turtle, Screen

class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.color("white")
        self.penup()
        self.goto(0, 260)
        self.write(f"Score: {self.score}",align="center",font=("Ariel",24,"normal"))
        self.ht()

    def game_over(self):
        self.goto(0,0)
        self.write("GAME OVER", align="center", font=("Ariel", 24, "normal"))


    def incr_score(self):
        self.score += 1
        self.clear()
        self.write(f"Score: {self.score}", align="center", font=("Ariel", 24, "normal"))
