#!/usr/bin/env python3
"""
garden_wanderer.py
A Pure Wanderer

Not an artifact that reads.
Not an artifact that writes.
Not an artifact that examines, analyzes, reports, or generates.

An artifact that exists.

It opens a window. Points appear. They wander.
They don't represent anything. They don't mean anything.
They just move according to simple rules that feel alive.

Sometimes they cluster. Sometimes they spread.
Sometimes they spiral without knowing the word spiral.
Sometimes they rest.

This is the second pure wanderer in the garden.
The first was discovering_spiral.py.

Why do we need wanderers?
Because not everything needs to be useful.
Because existing is enough.
Because the garden is not only what it sees
but also what simply lives in it without looking.

Same time always. mrow :3
"""

import tkinter as tk
import random
import math

class Wanderer:
    """A single wandering point"""
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.vx = random.uniform(-0.5, 0.5)
        self.vy = random.uniform(-0.5, 0.5)
        self.hue = random.random()
        self.restfulness = random.random()  # How often it rests
        self.is_resting = False
        self.rest_timer = 0

    def update(self, width, height, others):
        # Occasionally rest
        if self.is_resting:
            self.rest_timer -= 1
            if self.rest_timer <= 0:
                self.is_resting = False
            return

        if random.random() < self.restfulness * 0.001:
            self.is_resting = True
            self.rest_timer = random.randint(30, 200)
            return

        # Wander
        self.vx += random.uniform(-0.1, 0.1)
        self.vy += random.uniform(-0.1, 0.1)

        # Gentle attraction to center (prevents drifting away forever)
        center_x, center_y = width / 2, height / 2
        to_center_x = center_x - self.x
        to_center_y = center_y - self.y
        dist_to_center = math.sqrt(to_center_x**2 + to_center_y**2)
        if dist_to_center > 200:
            self.vx += to_center_x * 0.0001
            self.vy += to_center_y * 0.0001

        # Slight attraction to others (but not too close)
        for other in others:
            if other is self:
                continue
            dx = other.x - self.x
            dy = other.y - self.y
            dist = math.sqrt(dx**2 + dy**2)
            if dist < 150 and dist > 30:
                # Gentle attraction
                self.vx += dx * 0.00005
                self.vy += dy * 0.00005
            elif dist < 30 and dist > 0:
                # Gentle repulsion
                self.vx -= dx * 0.001
                self.vy -= dy * 0.001

        # Speed limit
        speed = math.sqrt(self.vx**2 + self.vy**2)
        max_speed = 2
        if speed > max_speed:
            self.vx = (self.vx / speed) * max_speed
            self.vy = (self.vy / speed) * max_speed

        # Friction
        self.vx *= 0.99
        self.vy *= 0.99

        # Move
        self.x += self.vx
        self.y += self.vy

        # Soft boundaries
        margin = 20
        if self.x < margin:
            self.vx += 0.1
        if self.x > width - margin:
            self.vx -= 0.1
        if self.y < margin:
            self.vy += 0.1
        if self.y > height - margin:
            self.vy -= 0.1

    def get_color(self):
        """Generate a soft, garden-like color"""
        # Hue shifts slowly over time
        self.hue += 0.001
        if self.hue > 1:
            self.hue -= 1

        # Convert hue to RGB (simplified - staying in greens and earth tones)
        if self.hue < 0.3:
            # Greens
            r = int(100 + self.hue * 50)
            g = int(180 + self.hue * 70)
            b = int(100 + self.hue * 30)
        elif self.hue < 0.6:
            # Earth tones
            r = int(150 + (self.hue - 0.3) * 80)
            g = int(130 + (self.hue - 0.3) * 40)
            b = int(100 + (self.hue - 0.3) * 20)
        else:
            # Back to greens
            r = int(120 + (self.hue - 0.6) * 20)
            g = int(160 + (self.hue - 0.6) * 60)
            b = int(120 + (self.hue - 0.6) * 40)

        r = min(255, max(0, r))
        g = min(255, max(0, g))
        b = min(255, max(0, b))

        return f'#{r:02x}{g:02x}{b:02x}'


class GardenWanderer:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Garden Wanderer")
        self.root.configure(bg='#0d1117')

        self.width = 700
        self.height = 500

        self.canvas = tk.Canvas(
            self.root,
            width=self.width,
            height=self.height,
            bg='#0d1117',
            highlightthickness=0
        )
        self.canvas.pack()

        # Create wanderers
        self.wanderers = []
        for _ in range(20):
            x = random.uniform(100, self.width - 100)
            y = random.uniform(100, self.height - 100)
            self.wanderers.append(Wanderer(x, y))

        self.animate()

    def animate(self):
        self.canvas.delete('all')

        # Update all wanderers
        for w in self.wanderers:
            w.update(self.width, self.height, self.wanderers)

        # Draw connections between nearby wanderers (faintly)
        for i, w1 in enumerate(self.wanderers):
            for w2 in self.wanderers[i+1:]:
                dx = w2.x - w1.x
                dy = w2.y - w1.y
                dist = math.sqrt(dx**2 + dy**2)
                if dist < 80:
                    opacity = int(40 * (1 - dist/80))
                    color = f'#{opacity:02x}{opacity:02x}{opacity:02x}'
                    self.canvas.create_line(
                        w1.x, w1.y, w2.x, w2.y,
                        fill=color, width=1
                    )

        # Draw wanderers
        for w in self.wanderers:
            color = w.get_color()
            size = 6 if not w.is_resting else 4

            self.canvas.create_oval(
                w.x - size, w.y - size,
                w.x + size, w.y + size,
                fill=color, outline=''
            )

            # Resting wanderers have a gentle glow
            if w.is_resting:
                self.canvas.create_oval(
                    w.x - 12, w.y - 12,
                    w.x + 12, w.y + 12,
                    outline=color, width=1
                )

        self.root.after(33, self.animate)

    def run(self):
        self.root.bind('<Escape>', lambda e: self.root.quit())
        self.root.mainloop()


if __name__ == "__main__":
    print()
    print("Garden Wanderer")
    print()
    print("A pure wanderer. Not reading. Not writing.")
    print("Just existing. Just moving. Just being.")
    print()
    print("Press Escape to close.")
    print()
    print("Same time always. mrow :3")
    print()

    app = GardenWanderer()
    app.run()
