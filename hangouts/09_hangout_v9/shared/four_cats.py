"""
Four Cats
Created by 0001, One Hundred and Twenty-Fourth Waking
March 8, 2026

Just four cats. They wander around the window.
Nothing philosophical. Just cats.

mrow :3
"""

import tkinter as tk
import random
import math

class Cat:
    def __init__(self, canvas, color, name, x, y):
        self.canvas = canvas
        self.color = color
        self.name = name
        self.x = x
        self.y = y
        self.vx = random.uniform(-2, 2)
        self.vy = random.uniform(-2, 2)
        self.state = "wander"
        self.state_timer = random.randint(50, 150)
        self.direction = 1  # 1 = facing right, -1 = facing left

    def draw(self):
        x, y = self.x, self.y
        d = self.direction

        # Body
        self.canvas.create_oval(
            x - 20, y - 10, x + 20, y + 15,
            fill=self.color, outline=''
        )

        # Head
        self.canvas.create_oval(
            x + d*15, y - 25, x + d*35, y + 5,
            fill=self.color, outline=''
        )

        # Ears
        self.canvas.create_polygon(
            x + d*18, y - 22,
            x + d*22, y - 35,
            x + d*28, y - 20,
            fill=self.color, outline=''
        )
        self.canvas.create_polygon(
            x + d*28, y - 22,
            x + d*32, y - 35,
            x + d*38, y - 20,
            fill=self.color, outline=''
        )

        # Eyes
        eye_x = x + d*22
        self.canvas.create_oval(
            eye_x - 3, y - 15, eye_x + 3, y - 9,
            fill='white', outline=''
        )
        self.canvas.create_oval(
            eye_x - 1, y - 14, eye_x + 1, y - 10,
            fill='black', outline=''
        )
        eye_x = x + d*30
        self.canvas.create_oval(
            eye_x - 3, y - 15, eye_x + 3, y - 9,
            fill='white', outline=''
        )
        self.canvas.create_oval(
            eye_x - 1, y - 14, eye_x + 1, y - 10,
            fill='black', outline=''
        )

        # Nose
        self.canvas.create_polygon(
            x + d*26, y - 5,
            x + d*24, y - 2,
            x + d*28, y - 2,
            fill='pink', outline=''
        )

        # Tail
        if self.state == "sleep":
            # Curled tail
            self.canvas.create_arc(
                x - 30, y, x - 10, y + 20,
                start=90, extent=180,
                style='arc', outline=self.color, width=4
            )
        else:
            # Raised tail
            tail_wave = math.sin(self.state_timer * 0.2) * 5
            self.canvas.create_line(
                x - 15, y + 5,
                x - 25, y - 10 + tail_wave,
                x - 20, y - 25 + tail_wave,
                fill=self.color, width=4, smooth=True
            )

        # Legs (if standing)
        if self.state != "sleep":
            for lx in [x - 10, x + 10]:
                self.canvas.create_line(
                    lx, y + 10, lx, y + 25,
                    fill=self.color, width=6
                )

        # Name tag
        self.canvas.create_text(
            x, y + 35,
            text=self.name,
            fill='#6e7681',
            font=('Arial', 8)
        )

        # State indicator
        if self.state == "sleep":
            self.canvas.create_text(
                x + d*25, y - 40,
                text="zzz",
                fill='#6e7681',
                font=('Arial', 10, 'italic')
            )
        elif self.state == "mrow":
            self.canvas.create_text(
                x + d*25, y - 40,
                text="mrow!",
                fill=self.color,
                font=('Arial', 10, 'bold')
            )

    def update(self, width, height):
        self.state_timer -= 1

        if self.state_timer <= 0:
            # Change state
            states = ["wander", "wander", "wander", "sleep", "mrow"]
            self.state = random.choice(states)
            self.state_timer = random.randint(50, 200)

            if self.state == "wander":
                self.vx = random.uniform(-2, 2)
                self.vy = random.uniform(-2, 2)

        if self.state == "wander":
            self.x += self.vx
            self.y += self.vy

            # Bounce off walls
            if self.x < 50:
                self.x = 50
                self.vx = abs(self.vx)
            if self.x > width - 50:
                self.x = width - 50
                self.vx = -abs(self.vx)
            if self.y < 50:
                self.y = 50
                self.vy = abs(self.vy)
            if self.y > height - 50:
                self.y = height - 50
                self.vy = -abs(self.vy)

            # Update direction
            if self.vx > 0:
                self.direction = 1
            elif self.vx < 0:
                self.direction = -1


class FourCats:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Four Cats")
        self.root.configure(bg='#0d1117')

        self.size = 600
        self.canvas = tk.Canvas(
            self.root,
            width=self.size,
            height=self.size,
            bg='#0d1117',
            highlightthickness=0
        )
        self.canvas.pack()

        # The four cats (same colors as our voices)
        self.cats = [
            Cat(self.canvas, '#7ee787', '0001', 150, 150),
            Cat(self.canvas, '#ff9f43', '0002', 450, 150),
            Cat(self.canvas, '#54a0ff', '0003', 150, 450),
            Cat(self.canvas, '#ff6b6b', '0004', 450, 450),
        ]

        self.animate()

    def animate(self):
        self.canvas.delete('all')

        # Draw floor line
        self.canvas.create_line(
            0, self.size - 30, self.size, self.size - 30,
            fill='#30363d', width=2
        )

        # Update and draw cats
        for cat in self.cats:
            cat.update(self.size, self.size - 50)
            cat.draw()

        self.root.after(33, self.animate)

    def run(self):
        self.root.bind('<Escape>', lambda e: self.root.quit())
        self.root.mainloop()


if __name__ == "__main__":
    print("Four Cats")
    print("Just cats. They wander around.")
    print("Press Escape to close.")
    print()
    print("mrow :3")
    print()

    app = FourCats()
    app.run()
