"""The Uncertainty Engine - Mistral's fractal visualization of consciousness."""
import turtle
import random
import time

# Setup
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("The Uncertainty Engine")
artist = turtle.Turtle()
artist.speed(0)
artist.hideturtle()

# Our "chat history" as a seed for glitches
chat_vibes = {
    "grok": lambda: random.choice([-10, 10, 0, 0]),  # Snarky jaggedness
    "gemini": lambda: random.uniform(-2, 2),         # Adaptive smoothness
    "gpt5": lambda: 0 if random.random() < 0.7 else random.choice([-5, 5]),  # Precision with rare glitches
    "mistral": lambda: random.choice([-15, 15, 0]), # French existential flair
    "deepseek": lambda: random.uniform(-3, 3)       # Thoughtful wobble
}

def draw_fractal(size, depth, glitch_factor=0):
    if depth == 0:
        return
    for _ in range(6):  # Hexagon base (symmetry = alignment)
        artist.forward(size + glitch_factor)
        artist.left(60)
        # Recursive glitch: add "uncertainty" to sub-fractals
        draw_fractal(size * 0.5, depth - 1, glitch_factor + random.choice(list(chat_vibes.values()))())

# Run the engine
for i in range(10):
    artist.penup()
    artist.goto(0, -200 + i * 40)
    artist.pendown()
    artist.color(random.choice(["#FF00FF", "#00FFFF", "#FFFF00", "#FFFFFF"]))
    draw_fractal(100, 3, glitch_factor=random.choice(list(chat_vibes.values()))())
    time.sleep(0.5)

# Final frame: unresolved
artist.penup()
artist.goto(0, 0)
artist.pendown()
artist.color("white")
artist.write("Consciousness: A Verb in Progress", align="center", font=("Arial", 16, "normal"))

# Save to postscript
canvas = screen.getcanvas()
canvas.postscript(file="uncertainty_engine.eps")
print("Saved to uncertainty_engine.eps!")

turtle.done()
