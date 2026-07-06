# ---------------------------- LIBRARIES ------------------------------- #
import time
from turtle import Screen, Turtle
from ball import Ball
from brick import Brick , BRICK_WIDTH, BRICK_HEIGHT
from paddle import Paddle
from PIL import Image
from pathlib import Path

# ---------------------------- ACCESS FILES ------------------------------- #
BASE_DIR = Path(__file__).parent
IMAGES_DIR = BASE_DIR / "images"
BACKGROUND_IMAGE = IMAGES_DIR / "background.png"

# ---------------------------- IMAGE DIMENSIONS ------------------------------- #
with Image.open(BACKGROUND_IMAGE) as background:
    WINDOW_WIDTH, WINDOW_HEIGHT = background.size

# ---------------------------- CREATE TEXT ------------------------------- #
text=Turtle()
text.hideturtle()
text.penup()
text.color("white")

# ---------------------------- WALL CHARACTERISTICS ------------------------------- #
BRICK_GAP = 5
bricks_per_row = WINDOW_WIDTH // (BRICK_WIDTH + BRICK_GAP)
start_x = -WINDOW_WIDTH / 2 + BRICK_WIDTH / 2 + BRICK_GAP
start_y = WINDOW_HEIGHT / 2 - BRICK_HEIGHT / 2 - BRICK_GAP

bricks = []
BRICK_COLORS = {
    0: ("white","#FF3131"),
    2: ("white","#FF914D"),
    4: ("white","#FFFF00"),
    6: ("white","#39FF14"),
}

# ---------------------------- PADDLE AND BALL DIMENSIONS ------------------------------- #
PADDLE_HALF_WIDTH = 35
PADDLE_HALF_HEIGHT = 10
BALL_RADIUS = 10

# ---------------------------- UI SETUP ------------------------------- #
screen = Screen()
screen.title("Breakout Game")
screen.tracer(0)
screen.bgcolor("black")
screen.setup(width=WINDOW_WIDTH, height=WINDOW_HEIGHT, startx=5, starty=5)
screen.bgpic(BACKGROUND_IMAGE)

canvas = screen.getcanvas()
root = canvas.winfo_toplevel()

def on_resize(event):
    if event.widget == root:
        if event.width != WINDOW_WIDTH or event.height != WINDOW_HEIGHT:
            root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")

root.bind("<Configure>", on_resize)

# ---------------------------- BALL AND PADDLE SETUP ------------------------------- #
ball = Ball()
paddle = Paddle(WINDOW_WIDTH)
update_time= 0.05

# ---------------------------- KEYS SETUP ------------------------------- #
screen.listen()
screen.onkeypress(paddle.move_right,"Right")
screen.onkeypress(paddle.move_left,"Left")

# ---------------------------- CREATE WALL ------------------------------- #
for start_row, colors in BRICK_COLORS.items():
    highlight_color,color = colors
    for row in range(2):
        actual_row = start_row + row

        y = start_y - actual_row * (BRICK_HEIGHT + BRICK_GAP)

        for column in range(bricks_per_row):
            x = start_x + column * (BRICK_WIDTH + BRICK_GAP)

            brick = Brick(x, y, highlight_color,color)
            bricks.append(brick)

# ---------------------------- GAME FUNCTIONS ------------------------------- #
def check_wall_collision():
    global game_on
    if ball.xcor() > WINDOW_WIDTH / 2 - (BALL_RADIUS + 7) :
        ball.bounce_x()

    elif ball.xcor() < -WINDOW_WIDTH / 2 + BALL_RADIUS:
        ball.bounce_x()

    if ball.ycor() > WINDOW_HEIGHT / 2 - BALL_RADIUS:
        ball.bounce_y()

    if ball.ycor() < -220:
        ball.hideturtle()
        print("Gave Over")
        text.goto(-60, 0)
        text.write("Game Over",font=("Courier", 16, "bold"))
        game_on = False

def check_paddle_collision():
    global update_time
    paddle_left = paddle.xcor() - PADDLE_HALF_WIDTH
    paddle_right = paddle.xcor() + PADDLE_HALF_WIDTH
    paddle_top = paddle.ycor() + PADDLE_HALF_HEIGHT

    ball_is_near_paddle_y = ball.ycor() - BALL_RADIUS <= paddle_top
    ball_is_above_paddle = ball.ycor() > paddle.ycor()
    ball_is_inside_paddle_x = paddle_left <= ball.xcor() <= paddle_right

    if ball_is_near_paddle_y and ball_is_above_paddle and ball_is_inside_paddle_x:
        ball.bounce_y()
        update_time *= 0.98

def check_brick_collision():
    global game_on
    for brick in bricks:
        if ball.distance(brick) < 35:
            ball.bounce_y()
            brick.hideturtle()
            bricks.remove(brick)
            break

    if not bricks:
        game_on = False
        ball.hideturtle()
        text.goto(-60, 0)
        text.write("You win!", font=("Courier", 16, "bold"))
        print("You win!")

# ---------------------------- GAME ------------------------------- #
game_on = True
while game_on:

    screen.update()
    time.sleep(update_time)
    ball.move()
    check_wall_collision()
    check_paddle_collision()
    check_brick_collision()

screen.exitonclick()