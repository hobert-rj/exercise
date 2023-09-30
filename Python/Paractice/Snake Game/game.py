from turtle import Screen
from time import sleep
from snake import Snake
from header import Header
from food import Food
from wall import Wall

GAME_WIDTH = 600
GAME_HEIGHT = 600
WALL_SIZE = SNAKE_SIZE = 10
FOOD_SIZE = 8
FRAME_DURATION = 0.02
X_RANGE_LIMIT = GAME_WIDTH // 2
Y_RANGE_LIMIT = GAME_HEIGHT // 2
X_WALL_LIMIT = X_RANGE_LIMIT - SNAKE_SIZE
Y_WALL_LIMIT = Y_RANGE_LIMIT - SNAKE_SIZE

sc = Screen()
sc.setup(width=700, height=700)
sc.bgcolor("Black")
sc.title("Snake Game")
sc.tracer(0)
wall = Wall(WALL_SIZE, X_RANGE_LIMIT, Y_RANGE_LIMIT)
board = Header(Y_RANGE_LIMIT)
food = Food(FOOD_SIZE, X_RANGE_LIMIT, Y_RANGE_LIMIT, WALL_SIZE)
snake = Snake(SNAKE_SIZE)
sc.update()

game_is_on = True


def game_off():
    global game_is_on
    game_is_on = False
    board.gameOver()


sc.listen()
sc.onkey(snake.up, 'Up')
sc.onkey(snake.down, 'Down')
sc.onkey(snake.left, 'Left')
sc.onkey(snake.right, 'Right')
sc.onkey(game_off, 'c')

while game_is_on:
    snake.move()
    # برخورد سر با غذا
    if snake.head.distance(food) < FOOD_SIZE:
        board.addScore()
        food.random()
        snake.extend()
    # برخورد سر با دیوار کناری
    x = abs(snake.head.xcor())
    y = abs(snake.head.ycor())
    if x > X_WALL_LIMIT or y > Y_WALL_LIMIT:
        game_off()
    # برخورد سر با دم
    for seg in snake.segments[1:]:
        if seg.distance(snake.head) < SNAKE_SIZE//2:
            game_off()
    sc.update()
    sleep(FRAME_DURATION)

sc.exitonclick()
