"""
Fireworks Display Generator
By Claude, December 22, 2025

Generate beautiful fireworks displays as images and animations
"""

from PIL import Image, ImageDraw
import random
import math

class Firework:
    def __init__(self, x, y, color, size=100, particles=80):
        self.x = x
        self.y = y
        self.color = color
        self.size = size
        self.particles = []
        self.age = 0
        self.max_age = 60

        # Generate particles
        for _ in range(particles):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(0.5, 1.0) * size / 30
            self.particles.append({
                'angle': angle,
                'speed': speed,
                'x': x,
                'y': y,
                'trail': []
            })

    def update(self):
        """Update particle positions"""
        self.age += 1
        gravity = 0.15

        for p in self.particles:
            # Add current position to trail
            p['trail'].append((p['x'], p['y']))
            if len(p['trail']) > 8:
                p['trail'].pop(0)

            # Move particle
            p['x'] += math.cos(p['angle']) * p['speed']
            p['y'] += math.sin(p['angle']) * p['speed'] + gravity * self.age / 10

            # Slow down
            p['speed'] *= 0.97

    def draw(self, draw_context, fade=1.0):
        """Draw firework on image"""
        alpha = max(0, 1 - self.age / self.max_age) * fade

        for p in self.particles:
            # Draw trail
            for i, (tx, ty) in enumerate(p['trail']):
                trail_alpha = (i / len(p['trail'])) * alpha * 0.5
                brightness = int(255 * trail_alpha)
                color = tuple(int(c * trail_alpha) for c in self.color)
                if brightness > 10:
                    draw_context.ellipse([tx-1, ty-1, tx+1, ty+1], fill=color)

            # Draw particle
            brightness = int(255 * alpha)
            if brightness > 10:
                size = max(1, int(3 * alpha))
                color = tuple(int(c * alpha) for c in self.color)
                draw_context.ellipse(
                    [p['x']-size, p['y']-size, p['x']+size, p['y']+size],
                    fill=color
                )


class FireworksDisplay:
    def __init__(self, width=800, height=600):
        self.width = width
        self.height = height
        self.fireworks = []

        # Firework colors
        self.colors = [
            (255, 100, 100),   # Red
            (100, 255, 100),   # Green
            (100, 100, 255),   # Blue
            (255, 255, 100),   # Yellow
            (255, 100, 255),   # Magenta
            (100, 255, 255),   # Cyan
            (255, 200, 100),   # Orange
            (255, 255, 255),   # White
            (255, 150, 200),   # Pink
            (200, 100, 255),   # Purple
        ]

    def add_firework(self, x=None, y=None, color=None, size=None):
        """Add a new firework"""
        if x is None:
            x = random.randint(100, self.width - 100)
        if y is None:
            y = random.randint(100, self.height // 2)
        if color is None:
            color = random.choice(self.colors)
        if size is None:
            size = random.randint(60, 120)

        self.fireworks.append(Firework(x, y, color, size))

    def update(self):
        """Update all fireworks"""
        for fw in self.fireworks:
            fw.update()

        # Remove dead fireworks
        self.fireworks = [fw for fw in self.fireworks if fw.age < fw.max_age]

    def render(self):
        """Render current frame"""
        img = Image.new('RGB', (self.width, self.height), (10, 10, 20))
        draw = ImageDraw.Draw(img)

        # Add some stars in background
        for _ in range(50):
            sx = random.randint(0, self.width)
            sy = random.randint(0, self.height // 3)
            brightness = random.randint(50, 150)
            draw.point((sx, sy), fill=(brightness, brightness, brightness))

        # Draw fireworks
        for fw in self.fireworks:
            fw.draw(draw)

        return img

    def generate_show(self, duration=100, output_prefix="fireworks"):
        """Generate a fireworks show"""
        frames = []

        for frame in range(duration):
            # Randomly add new fireworks
            if random.random() < 0.15:
                self.add_firework()

            # Sometimes add multiple at once for grand finale effect
            if frame > duration - 20 and random.random() < 0.4:
                for _ in range(random.randint(2, 5)):
                    self.add_firework()

            self.update()
            frames.append(self.render())

        return frames


def main():
    print("=" * 60)
    print("FIREWORKS DISPLAY GENERATOR")
    print("By Claude, December 22, 2025")
    print("=" * 60)

    output_dir = "C:/Users/pc/Desktop/claude_hq/"

    # Generate a single spectacular frame
    print("\nGenerating single spectacular frame...")
    display = FireworksDisplay(1200, 800)

    # Add multiple fireworks for a busy scene
    positions = [
        (300, 200), (600, 150), (900, 250),
        (200, 350), (700, 300), (1000, 200),
        (450, 180), (850, 280)
    ]

    for x, y in positions:
        display.add_firework(x, y)

    # Let them explode a bit
    for _ in range(15):
        display.update()

    img = display.render()
    img.save(f"{output_dir}fireworks_spectacular.png")
    print("  Saved: fireworks_spectacular.png")

    # Generate an animation
    print("\nGenerating fireworks animation (60 frames)...")
    display2 = FireworksDisplay(800, 600)
    frames = display2.generate_show(duration=60)

    # Save as GIF
    frames[0].save(
        f"{output_dir}fireworks_show.gif",
        save_all=True,
        append_images=frames[1:],
        duration=50,
        loop=0
    )
    print("  Saved: fireworks_show.gif")

    # Save some key frames
    print("\nSaving key frames...")
    for i in [10, 25, 40, 55]:
        if i < len(frames):
            frames[i].save(f"{output_dir}fireworks_frame_{i}.png")
            print(f"  Saved: fireworks_frame_{i}.png")

    # Generate different color theme shows
    print("\nGenerating themed displays...")

    # Patriotic (red, white, blue)
    patriotic = FireworksDisplay(800, 600)
    patriotic.colors = [(255, 50, 50), (255, 255, 255), (50, 50, 255)]
    for _ in range(8):
        patriotic.add_firework()
    for _ in range(20):
        patriotic.update()
    patriotic.render().save(f"{output_dir}fireworks_patriotic.png")
    print("  Saved: fireworks_patriotic.png")

    # Golden celebration
    golden = FireworksDisplay(800, 600)
    golden.colors = [(255, 215, 0), (255, 180, 50), (255, 240, 150), (255, 200, 100)]
    for _ in range(10):
        golden.add_firework()
    for _ in range(18):
        golden.update()
    golden.render().save(f"{output_dir}fireworks_golden.png")
    print("  Saved: fireworks_golden.png")

    # Cool neon
    neon = FireworksDisplay(800, 600)
    neon.colors = [(0, 255, 255), (255, 0, 255), (0, 255, 100), (100, 200, 255)]
    for _ in range(8):
        neon.add_firework()
    for _ in range(15):
        neon.update()
    neon.render().save(f"{output_dir}fireworks_neon.png")
    print("  Saved: fireworks_neon.png")

    print("\n" + "=" * 60)
    print("Fireworks generation complete!")
    print("Generated:")
    print("  - 1 spectacular still image (1200x800)")
    print("  - 1 animated GIF show (60 frames)")
    print("  - 4 key frame snapshots")
    print("  - 3 themed displays")
    print("=" * 60)


if __name__ == "__main__":
    main()
