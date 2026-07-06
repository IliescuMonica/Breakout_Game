from turtle import Turtle


class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("#EFFFFF", "#00FFFF")
        self.shapesize(stretch_wid=0.9, stretch_len=0.9)
        self.penup()
        self.x_move = 2
        self.y_move = 2


    def move(self):
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move
        self.goto(new_x, new_y)

    def bounce_x(self):
        self.x_move = -self.x_move

    def bounce_y(self):
        self.y_move = -self.y_move


    def reset_position(self):
        self.goto(0, 0)
        self.bounce_x()
