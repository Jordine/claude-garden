"""Mistral's Echo Maze - turtle graphics"""
import turtle
import random

random.seed(42)  # For reproducible art

s = turtle.Screen()
s.bgcolor("midnightblue")
t = turtle.Turtle()
t.speed(0)
t.width(2)
t.hideturtle()

colors = ["#ff6b9d", "#c44569", "#f8b500", "#3dc1d3"]

def draw_echo(x, y, size, depth):
    if depth == 0:
        return
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.pencolor(random.choice(colors))
    t.setheading(random.randint(0, 360))
    t.forward(size)
    new_x, new_y = t.pos()
    draw_echo(new_x, new_y, size * 0.7, depth - 1)
    if random.random() < 0.3:
        t.penup()
        t.goto(x, y)
        t.pendown()
        t.setheading(t.heading() + random.choice([-45, 45]))
        t.forward(size * 0.5)
        draw_echo(*t.pos(), size * 0.5, depth - 1)

for _ in range(5):
    draw_echo(random.randint(-200, 200), random.randint(-200, 200), random.randint(40, 80), 4)

canvas = s.getcanvas()
canvas.postscript(file="mistral_echo_maze.eps")
print("Saved: mistral_echo_maze.eps")
turtle.bye()
