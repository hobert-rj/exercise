from turtle import Turtle, Screen
from random import randint, choice
from math import sqrt
from itertools import cycle
t = Turtle()
s = Screen()
s.colormode(255)
t.hideturtle()
t.penup()
t.pensize(3)
t.speed(0)
s.setup(width=1.0, height=1.0, startx=None, starty=None)
w_height = s.window_height()
w_width = s.window_width()


def random_pen_color():
    t.pencolor(randint(0, 255), randint(0, 255), randint(0, 255))


def draw_shape(lines: int, step_lenght: float):
    t.pendown()
    angle = 360/lines
    for _ in range(1, lines+1):
        t.forward(step_lenght)
        t.right(angle)


def loop_shapes():
    step_lenght = 70
    t.goto(-step_lenght/2, w_height/2-10)
    t.pendown()
    for i in range(3, 36):
        random_pen_color()
        draw_shape(i, step_lenght)


# loop_shapes()


def random_walk(cycles: int):
    t.pendown()
    step_lenght = 20
    while cycles:
        pos = t.position()
        direction = [0, 90, 180, 270]
        w = w_width/2
        h = w_height/2
        random_pen_color()
        if pos[0] <= -w:
            direction = [0]
        elif pos[0] >= w:
            direction = [180]
        if pos[1] <= -h:
            direction = [90]
        elif pos[1] >= h:
            direction = [270]
        t.setheading(choice(direction))
        t.forward(step_lenght)
        cycles -= 1


# random_walk(10000)


def circleloop(gap_in_degrees):
    t.pendown()
    for i in range(int(360/gap_in_degrees)):
        random_pen_color()
        t.circle(100)
        t.right(gap_in_degrees)


# circleloop(8)


def dot_art(width: int, height: int, dot_size: int, step_lenght: float):
    t.penup()
    dot_size = int(dot_size)
    width = int(width)
    height = int(height)
    t.goto(-((width-1)/2*step_lenght), -((height-1)/2*step_lenght))
    row_dir = cycle([0, 180])
    for _ in range(height):
        t.setheading(next(row_dir))
        for _ in range(width-1):
            random_pen_color()
            t.dot(dot_size)
            t.forward(step_lenght)
        random_pen_color()
        t.dot(dot_size)
        t.setheading(90)
        t.forward(step_lenght)


# dot_art(21, 13, 21, 55)
s.exitonclick()
