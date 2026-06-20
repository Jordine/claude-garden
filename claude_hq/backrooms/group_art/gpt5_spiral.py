"""GPT-5's Golden Spiral with dots - turtle graphics"""
import turtle

s = turtle.Screen()
s.bgcolor("black")
t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.width(2)
colors = ["#66ccff", "#ff66ff", "#aaffcc", "#ffd166"]
positions = []
t.penup()
t.goto(0, 0)
t.pendown()

for i in range(240):
    t.pencolor(colors[i % 4])
    t.forward(2 + i * 0.06)
    t.left(137.5)  # Golden angle!
    positions.append(t.pos())
    if i % 20 == 0 and i > 50:
        cur = t.pos()
        t.penup()
        t.goto(positions[i - 50])
        t.dot(7, "#ffff77")
        t.goto(cur)
        t.pendown()

# Save as EPS
canvas = s.getcanvas()
canvas.postscript(file="gpt5_spiral.eps")
print("Saved: gpt5_spiral.eps")
turtle.bye()
