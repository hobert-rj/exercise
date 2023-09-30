from turtle import Turtle
from random import randint


class Food(Turtle):
    def __init__(self, size, xRangeLimit, yRangeLimit, wallSize):
        super().__init__()
        self.penup()
        self.color("Blue")
        self.shape("circle")
        self.turtlesize = size / 20
        self.shapesize(self.turtlesize)
        self.xRangeLimit = xRangeLimit-wallSize
        self.yRangeLimit = yRangeLimit-wallSize
        self.random()

    def random(self):
        self.goto(randint(-self.xRangeLimit, self.xRangeLimit),
                  randint(-self.yRangeLimit, self.yRangeLimit))
