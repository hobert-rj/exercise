from turtle import Turtle


class Wall:
    def __init__(self, size, xRangeLimit, yRangeLimit):
        self.segments: list[Turtle] = []
        self.size = size
        self.turtlesize = size / 20
        self.xRangeLimit = xRangeLimit
        self.yRangeLimit = yRangeLimit
        self.buildArround()

    def addSegment(self, position: tuple):
        t = Turtle()
        t.penup()
        t.color("Gray")
        t.shape("square")
        t.shapesize(self.turtlesize)
        t.goto(position)
        self.segments.append(t)

    def buildArround(self):
        for i in range(-self.xRangeLimit, self.xRangeLimit+self.size, self.size):
            self.addSegment((i, self.yRangeLimit))
            self.addSegment((i, -self.yRangeLimit))
        for i in range(-self.yRangeLimit+self.size, self.yRangeLimit, self.size):
            self.addSegment((self.xRangeLimit, i))
            self.addSegment((-self.xRangeLimit, i))
