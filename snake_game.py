from turtle import Turtle,Screen
import time
from snake import Snake
from food import Food
from score import Score

scr = Screen()
scr.setup(width=600, height=600)
scr.bgcolor("black")
scr.title("Eat and Die")
scr.tracer(0)

snake1 = Snake()
food1 = Food()
score1 = Score()
scr.listen()
scr.onkey(snake1.up,"Up")
scr.onkey(snake1.down,"Down")
scr.onkey(snake1.left,"Left")
scr.onkey(snake1.right,"Right")

game_on = True
while game_on:
    scr.update()
    time.sleep(0.2)
    snake1.move()

    if snake1.head.distance(food1) < 15:
        food1.refresh()
        snake1.extend()
        score1.incr_score()


    if snake1.head.xcor() > 280 or snake1.head.xcor() < -280 or snake1.head.ycor() > 280 or snake1.head.ycor() < -280:
        game_on = False
        score1.game_over()

    for i in snake1.segments[1:]:
        if snake1.head.distance(i) < 10:
            game_on = False
            score1.game_over()


scr.exitonclick()
