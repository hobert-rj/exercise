import turtle

UP = 90
DOWN = 270
RIGHT = 0
LEFT = 180


class Snake():
    def __init__(self, size):
        self.segments: list[turtle.Turtle] = []
        self.size = size
        self.turtleSize = size/20
        for i in range(3):
            self.addSegment((-size*i, 0))
        self.head = self.segments[0]
        self.head.color("red")

    def addSegment(self, position: tuple):
        t = turtle.Turtle()
        t.penup()
        t.color("Green" if len(self.segments)&1==0 else "Yellow")
        t.shape("square")
        t.shapesize(self.turtleSize)
        t.goto(position)
        self.segments.append(t)
        
    def extend(self):
        self.addSegment(self.segments[-1].position())

    def move(self):
        for seg_i in range(len(self.segments) - 1, 0, -1):
            pre = seg_i - 1
            self.segments[seg_i].goto(
                self.segments[pre].xcor(), self.segments[pre].ycor())
        self.head.forward(self.size)

    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)

    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)
