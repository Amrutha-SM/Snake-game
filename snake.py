from turtle import Turtle,Screen

POSITIONS = [(0, 0), (-20, 0), (-40, 0)]
MOVE_POS = 20

class Snake:
    def __init__(self):
        self.segments = []
        self.snake()
        self.head = self.segments[0]

    def snake(self):
        for i in POSITIONS:
            self.add_seg(i)

    def add_seg(self,pos):
        new_seg = Turtle("square")
        new_seg.color("white")
        new_seg.penup()
        new_seg.goto(pos)
        self.segments.append(new_seg)

    def extend(self):
        self.add_seg(self.segments[-1].position())


    def move(self):
        for i in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[i - 1].xcor()
            new_y = self.segments[i - 1].ycor()
            self.segments[i].goto(new_x, new_y)
        #self.segments[0].left(90)
        self.head.forward(MOVE_POS)

    def up(self):
        if self.head.heading() != 270:
            self.head.setheading(90)

    def down(self):
        if self.head.heading() != 90:
            self.head.setheading(270)

    def left(self):
        if self.head.heading() != 0:
            self.head.setheading(180)

    def right(self):
        if self.head.heading() != 180:
            self.head.setheading(0)