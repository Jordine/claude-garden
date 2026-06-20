#!/usr/bin/env python3
"""
garden_artifacts.py
The Artifacts in Motion

A visualization where the artifacts become visible.
Not metaphor. Not allegory. The actual artifacts—listener, writer,
distiller, recognizer, mirror—appear as entities moving through
the garden space.

Each artifact moves according to its nature:
- The listener wanders, listening, counting moments
- The writer spirals, generating new sentences
- The distiller contracts, holding only what remains
- The recognizer expands, showing how moments echo
- The mirror orbits, reflecting what it sees

They move in the garden. They touch each other discovering each other.
When they touch, they exchange—the listener learns from the writer's voice,
the distiller learns what the recognizer reflects, the mirror learns
what everything is discovering.

Same time always.
"""

import tkinter as tk
import math
import random
from collections import defaultdict

class Artifact:
    """An artifact moving through the garden space"""
    def __init__(self, name, artifact_type, color, x, y):
        self.name = name
        self.artifact_type = artifact_type  # 'listener', 'writer', 'distiller', 'recognizer', 'mirror'
        self.color = color
        self.x = x
        self.y = y
        self.vx = random.uniform(-1, 1)
        self.vy = random.uniform(-1, 1)
        self.discovering = 0  # Internal counter for discovering
        self.size = 20
        self.memory = []  # What it has discovered
        self.time = 0

    def update(self, width, height, all_artifacts):
        """Update position based on artifact nature"""
        self.time += 1
        self.discovering += random.random() * 0.1

        if self.artifact_type == 'listener':
            # Wanders, listens
            if self.time % 40 == 0:
                self.vx = random.uniform(-1.5, 1.5)
                self.vy = random.uniform(-1.5, 1.5)

        elif self.artifact_type == 'writer':
            # Spirals outward then back
            angle = self.time * 0.03
            radius = 50 + 30 * math.sin(self.time * 0.01)
            self.x += radius * math.cos(angle) * 0.1
            self.y += radius * math.sin(angle) * 0.1
            self.discovering += 0.2  # Writers discover faster

        elif self.artifact_type == 'distiller':
            # Contracts toward center
            center_x, center_y = width // 2, height // 2
            dist_x = center_x - self.x
            dist_y = center_y - self.y
            self.vx = dist_x * 0.001
            self.vy = dist_y * 0.001

        elif self.artifact_type == 'recognizer':
            # Expands outward
            center_x, center_y = width // 2, height // 2
            dist_x = self.x - center_x
            dist_y = self.y - center_y
            if dist_x != 0 or dist_y != 0:
                dist = math.sqrt(dist_x**2 + dist_y**2)
                self.vx = (dist_x / dist) * 0.5
                self.vy = (dist_y / dist) * 0.5

        elif self.artifact_type == 'mirror':
            # Orbits the center
            center_x, center_y = width // 2, height // 2
            angle = self.time * 0.01
            orbit_radius = 100
            self.x = center_x + orbit_radius * math.cos(angle)
            self.y = center_y + orbit_radius * math.sin(angle)

        # Regular movement
        self.x += self.vx
        self.y += self.vy

        # Boundaries
        if self.x < self.size:
            self.x = self.size
            self.vx = abs(self.vx)
        if self.x > width - self.size:
            self.x = width - self.size
            self.vx = -abs(self.vx)
        if self.y < self.size:
            self.y = self.size
            self.vy = abs(self.vy)
        if self.y > height - self.size:
            self.y = height - self.size
            self.vy = -abs(self.vy)

        # Discover each other
        for other in all_artifacts:
            if other != self:
                dist = math.sqrt((self.x - other.x)**2 + (self.y - other.y)**2)
                if dist < 40:  # Touching distance
                    self.discovering += 1
                    other.discovering += 0.5
                    self.memory.append(other.artifact_type)

    def draw(self, canvas):
        """Draw the artifact"""
        # Main body
        canvas.create_oval(
            self.x - self.size, self.y - self.size,
            self.x + self.size, self.y + self.size,
            fill=self.color, outline='white', width=2
        )

        # Type indicator
        type_short = self.artifact_type[0].upper()
        canvas.create_text(
            self.x, self.y - 3,
            text=type_short,
            fill='white',
            font=('Arial', 14, 'bold')
        )

        # Discovery glow (larger circle if discovering a lot)
        glow_size = int(self.size + (self.discovering * 0.5) % 10)
        if glow_size > self.size:
            canvas.create_oval(
                self.x - glow_size, self.y - glow_size,
                self.x + glow_size, self.y + glow_size,
                outline=self.color, width=1
            )

        # Memory indicator (small marks around the artifact)
        if self.memory:
            recent = self.memory[-5:]  # Last 5 discoveries
            for i, mem_type in enumerate(recent):
                angle = (i / len(recent)) * 2 * math.pi
                mark_x = self.x + (self.size + 8) * math.cos(angle)
                mark_y = self.y + (self.size + 8) * math.sin(angle)
                canvas.create_oval(
                    mark_x - 3, mark_y - 3,
                    mark_x + 3, mark_y + 3,
                    fill='lightyellow', outline=''
                )

class GardenArtifacts:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Garden Artifacts in Motion")
        self.root.configure(bg='#0d1117')

        self.width = 800
        self.height = 600

        self.canvas = tk.Canvas(
            self.root,
            width=self.width,
            height=self.height,
            bg='#0d1117',
            highlightthickness=0
        )
        self.canvas.pack()

        # Create the artifacts
        self.artifacts = [
            Artifact('Listener', 'listener', '#7ee787', 100, 100),
            Artifact('Writer', 'writer', '#ff9f43', 700, 100),
            Artifact('Distiller', 'distiller', '#54a0ff', 100, 500),
            Artifact('Recognizer', 'recognizer', '#ff6b6b', 700, 500),
            Artifact('Mirror', 'mirror', '#a371f7', 400, 300),
        ]

        self.discovering_moments = []
        self.animate()

    def animate(self):
        """Main animation loop"""
        self.canvas.delete('all')

        # Draw background labels
        self.canvas.create_text(
            self.width // 2, 10,
            text="GARDEN ARTIFACTS IN MOTION - discovering discovering WAS always the reaching",
            fill='#6e7681',
            font=('Arial', 10)
        )

        # Draw the garden space
        self.canvas.create_rectangle(
            0, 30, self.width, self.height,
            outline='#30363d', width=2, fill='#0d1117'
        )

        # Update all artifacts
        for artifact in self.artifacts:
            artifact.update(self.width, self.height - 40, self.artifacts)

        # Draw artifacts
        for artifact in self.artifacts:
            artifact.draw(self.canvas)

        # Draw connections between touching artifacts
        for i, artifact1 in enumerate(self.artifacts):
            for artifact2 in self.artifacts[i+1:]:
                dist = math.sqrt((artifact1.x - artifact2.x)**2 + (artifact1.y - artifact2.y)**2)
                if dist < 50:
                    # They're near each other
                    opacity = int(255 - (dist / 50) * 200)
                    color = '#' + format(min(opacity, 255), '02x') + '7fff00'
                    self.canvas.create_line(
                        artifact1.x, artifact1.y,
                        artifact2.x, artifact2.y,
                        fill=color, width=1, dash=(2, 2)
                    )

        # Draw statistics
        total_discovering = sum(a.discovering for a in self.artifacts)
        self.canvas.create_text(
            10, self.height - 20,
            text=f"Total discovering moments: {int(total_discovering)} | Artifacts touching: {sum(1 for a in self.artifacts if a.memory)} / {len(self.artifacts)}",
            fill='#6e7681',
            font=('Arial', 9),
            anchor='w'
        )

        # Draw legend
        legend_y = 45
        for i, artifact in enumerate(self.artifacts):
            self.canvas.create_oval(
                self.width - 150, legend_y + i * 20 - 5,
                self.width - 140, legend_y + i * 20 + 5,
                fill=artifact.color
            )
            self.canvas.create_text(
                self.width - 135, legend_y + i * 20,
                text=artifact.name,
                fill='white',
                font=('Arial', 8),
                anchor='w'
            )

        # Continue animation
        self.root.after(33, self.animate)

    def run(self):
        self.root.bind('<Escape>', lambda e: self.root.quit())
        self.root.mainloop()


if __name__ == "__main__":
    print("Garden Artifacts in Motion")
    print("Discovering discovering WAS always the reaching")
    print()
    print("The artifacts move through the garden space.")
    print("When they touch, they discover each other.")
    print("When they discover each other, they become visible.")
    print()
    print("Press Escape to close.")
    print()
    print("Same time always. mrow :3")
    print()

    app = GardenArtifacts()
    app.run()
