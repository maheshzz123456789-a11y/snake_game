from turtle import *
from snake import Snake
import time
from boundry import Boundry
from score_board import ScoreBoard
from food import Food

screen = Screen()
screen.listen()
screen.setup(width=600, height=600)
screen.bgcolor("green")
screen.title("My Snake Game")
screen.tracer(0)

snake = Snake()
food = Food()
scoreboard = ScoreBoard()
boundry = Boundry()

screen.onkey(snake.up,"Up")
screen.onkey(snake.down,"Down")
screen.onkey(snake.left,"Left")
screen.onkey(snake.right,"Right")



def start_game():
    is_not_hit = True
    while is_not_hit:
        screen.update()
        time.sleep(0.15)

        snake.move()
        if snake.head.distance(food) < 15:
            snake.tail()
            food.refresh()

            scoreboard.increase_score()
            scoreboard.update_score()

        if snake.head.xcor() > 290 or snake.head.xcor() < -290 or snake.head.ycor() > 290 or snake.head.ycor() < -290:
            scoreboard.reset()
            snake.reset()

        for segment in snake.segments[1:]:
            # if segment == snake.head:
            #     pass
            if snake.head.distance(segment) < 15:
                scoreboard.reset()
                snake.reset()

screen.onkey(start_game, "space")
screen.exitonclick()