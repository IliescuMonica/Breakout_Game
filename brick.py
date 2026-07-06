from turtle import Turtle

BRICK_WIDTH = 60
BRICK_HEIGHT = 20

class Brick(Turtle):
    def __init__(self, x, y, highlight_color,color):
        super().__init__()
        self.shape("square")
        self.shapesize(stretch_wid=1, stretch_len=3)
        self.color(highlight_color,color)
        self.penup()
        self.goto(x, y)