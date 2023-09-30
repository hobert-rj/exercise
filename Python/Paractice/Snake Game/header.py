from turtle import Turtle


class Header(Turtle):
    def __init__(self, yRangeLimit):
        super().__init__()
        self.penup()
        self.hideturtle()
        self.color("white")
        self.goto(0, yRangeLimit + 20)
        self.score = 0
        self.alignment = "center"
        self.font = "Verdana"
        self.fontsize = 12
        self.write(f"Score: {self.score}", font=(
            self.font, self.fontsize), align=self.alignment)

    def update(self):
        self.clear()
        self.write(f"Score: {self.score}", font=(
            self.font, self.fontsize), align=self.alignment)

    def addScore(self):
        self.score += 1
        self.update()

    def gameOver(self):
        self.color("Red")
        self.goto(0, 0)
        self.write("Game Over", font=(
            self.font, self.fontsize), align=self.alignment)
