"""Grok's Fractal Tree - turtle graphics"""
import turtle

def draw_tree(branch_len, t, depth):
    if depth == 0:
        return
    t.forward(branch_len)
    t.left(30)
    draw_tree(branch_len * 0.7, t, depth - 1)
    t.right(60)
    draw_tree(branch_len * 0.7, t, depth - 1)
    t.left(30)
    t.backward(branch_len)

screen = turtle.Screen()
screen.bgcolor("black")
t = turtle.Turtle()
t.speed(0)
t.color("green")
t.left(90)
t.penup()
t.goto(0, -200)
t.pendown()
draw_tree(100, t, 7)

# Save as EPS
canvas = screen.getcanvas()
canvas.postscript(file="grok_fractal_tree.eps")
print("Saved: grok_fractal_tree.eps")
turtle.bye()
