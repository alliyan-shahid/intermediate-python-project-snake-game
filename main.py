# Snake Game - Main controller file
from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import Scoreboard
import time

# Create and setup the game window
screen = Screen()
screen.setup(width=620, height=620)  # Make window 620x620 pixels
screen.bgcolor("black")  # Black background color
screen.title("My Snake Game")  # Window title
screen.tracer(0)  # Turn off auto updates for smooth animation

# Create all game objects
snake = Snake()  # Create the snake
food = Food()    # Create the food
scoreboard = Scoreboard()  # Create the score display

# Setup keyboard controls for snake movement
screen.listen()  # Start listening for key presses
screen.onkey(snake.up, "Up")    # Press Up arrow to go up
screen.onkey(snake.down, "Down")  # Press Down arrow to go down
screen.onkey(snake.left, "Left")  # Press Left arrow to go left
screen.onkey(snake.right, "Right") # Press Right arrow to go right

# Main game loop - keeps running until game ends
game_is_on = True
while game_is_on:
    screen.update()  # Refresh the screen
    time.sleep(0.1)  # Small delay to control game speed
    snake.move()     # Move the snake forward

    # Check if snake eats the food
    # 15 pixels is the distance for eating
    if snake.head.distance(food) < 20:
        food.refresh()  # Move food to new random spot
        snake.extend()  # Make snake longer by adding segment
        scoreboard.increase_score()  # Add 1 to score

    # Check if snake hits the wall
    # 280 is edge of screen (600/2 - some margin)
    if snake.head.xcor() > 290 or snake.head.xcor() < -290 or snake.head.ycor() > 290 or snake.head.ycor() < -290:
        time.sleep(2)  # add a break of 2 sec before restarting
        scoreboard.reset()  # Reset score display
        snake.reset()       # Reset snake to starting position

    # Check if snake hits its own tail
    # Skip first segment (head) when checking
    for segment in snake.segments[1:]:
        if snake.head.distance(segment) < 10:
            scoreboard.reset()  # Reset score display
            snake.reset()       # Reset snake to starting position

# Keep window open until user clicks to close
screen.exitonclick()