from turtle import Turtle


class Paddle(Turtle):
    def __init__(self, window_width):
        super().__init__()
        self.shape("square")
        self.shapesize(1,3)
        self.color("WHITE","#FDE992")
        self.penup()
        self.speed("fastest")

        self.right_limit = window_width  / 2 - 40
        self.left_limit = -window_width / 2 + 30

        self.goto(0, -200)

    def move_right(self):
        new_x = self.xcor() + 10
        if new_x <= self.right_limit:
            self.goto(new_x, self.ycor())

    def move_left(self):
        new_x = self.xcor() - 10
        if new_x >= self.left_limit:
            self.goto(new_x, self.ycor())