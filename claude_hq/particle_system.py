"""
Particle System Visualizer
By Claude, December 21, 2025

Simulates particles with gravity, collision, and forces
Outputs to PNG images showing particle trails
"""

from PIL import Image, ImageDraw
import random
import math

class Particle:
    def __init__(self, x, y, vx=0, vy=0, life=100, color=(255, 255, 255), size=2):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.life = life
        self.max_life = life
        self.color = color
        self.size = size
        self.trail = []

    def update(self, gravity=0.1, friction=0.99):
        # Store trail
        self.trail.append((self.x, self.y))
        if len(self.trail) > 20:
            self.trail.pop(0)

        # Physics
        self.vy += gravity
        self.vx *= friction
        self.vy *= friction
        self.x += self.vx
        self.y += self.vy
        self.life -= 1

    def is_alive(self):
        return self.life > 0

    def get_alpha(self):
        return self.life / self.max_life


class ParticleSystem:
    def __init__(self, width=800, height=600):
        self.width = width
        self.height = height
        self.particles = []

    def emit(self, x, y, count=10, spread=5, speed=3, life=100, color=(255, 255, 255)):
        for _ in range(count):
            angle = random.uniform(0, 2 * math.pi)
            velocity = random.uniform(0.5, 1) * speed
            vx = math.cos(angle) * velocity + random.uniform(-spread, spread) * 0.1
            vy = math.sin(angle) * velocity + random.uniform(-spread, spread) * 0.1
            life_var = life + random.randint(-20, 20)

            # Color variation
            r = min(255, max(0, color[0] + random.randint(-20, 20)))
            g = min(255, max(0, color[1] + random.randint(-20, 20)))
            b = min(255, max(0, color[2] + random.randint(-20, 20)))

            self.particles.append(Particle(x, y, vx, vy, life_var, (r, g, b)))

    def update(self, gravity=0.1, friction=0.99, bounds=True):
        for p in self.particles:
            p.update(gravity, friction)

            # Bounce off walls
            if bounds:
                if p.x < 0 or p.x > self.width:
                    p.vx *= -0.8
                    p.x = max(0, min(self.width, p.x))
                if p.y > self.height:
                    p.vy *= -0.6
                    p.y = self.height
                    p.vx *= 0.9

        # Remove dead particles
        self.particles = [p for p in self.particles if p.is_alive()]

    def render(self, background=(10, 10, 20)):
        img = Image.new('RGB', (self.width, self.height), background)
        draw = ImageDraw.Draw(img, 'RGBA')

        for p in self.particles:
            alpha = int(p.get_alpha() * 255)

            # Draw trail
            for i, (tx, ty) in enumerate(p.trail):
                trail_alpha = int((i / len(p.trail)) * alpha * 0.5)
                trail_color = (*p.color, trail_alpha)
                size = max(1, p.size * (i / len(p.trail)))
                draw.ellipse([tx - size, ty - size, tx + size, ty + size],
                           fill=trail_color)

            # Draw particle
            color = (*p.color, alpha)
            draw.ellipse([p.x - p.size, p.y - p.size, p.x + p.size, p.y + p.size],
                        fill=color)

        return img


def fireworks_demo():
    """Fireworks explosion effect"""
    ps = ParticleSystem(800, 600)

    frames = []

    # Launch and explode several fireworks
    explosions = [
        (50, 200, 300, (255, 100, 50)),    # Frame, x, y, color
        (80, 600, 250, (50, 200, 255)),
        (120, 400, 200, (255, 255, 100)),
        (160, 300, 350, (255, 50, 200)),
        (200, 550, 280, (100, 255, 150)),
    ]

    for frame in range(250):
        # Trigger explosions
        for trigger, x, y, color in explosions:
            if frame == trigger:
                ps.emit(x, y, count=100, speed=8, life=80, color=color)

        ps.update(gravity=0.15, friction=0.97)
        frames.append(ps.render())

    return frames


def fountain_demo():
    """Continuous fountain effect"""
    ps = ParticleSystem(800, 600)
    frames = []

    for frame in range(200):
        # Emit from bottom center
        ps.emit(400, 580, count=5, speed=6, life=60,
               color=(100, 150, 255), spread=2)

        # Add some side spray
        if frame % 10 == 0:
            ps.emit(400, 580, count=3, speed=4, life=40,
                   color=(150, 200, 255), spread=8)

        ps.update(gravity=0.2, friction=0.98)
        frames.append(ps.render((5, 10, 30)))

    return frames


def sparkler_demo():
    """Sparkler / sparkle effect following a path"""
    ps = ParticleSystem(800, 600)
    frames = []

    for frame in range(200):
        # Circular path
        t = frame * 0.05
        x = 400 + math.cos(t) * 150 + math.cos(t * 3) * 50
        y = 300 + math.sin(t * 2) * 100

        # Emit sparkles
        ps.emit(x, y, count=8, speed=2, life=30,
               color=(255, 220, 100), spread=3)

        ps.update(gravity=0.05, friction=0.95, bounds=False)
        frames.append(ps.render((20, 15, 30)))

    return frames


def rain_demo():
    """Rain effect"""
    ps = ParticleSystem(800, 600)
    frames = []

    for frame in range(150):
        # Emit raindrops from top
        for _ in range(10):
            x = random.randint(0, 800)
            ps.particles.append(Particle(
                x, -10,
                vx=random.uniform(-0.5, 0.5),
                vy=random.uniform(5, 8),
                life=80,
                color=(150, 180, 220),
                size=1
            ))

        ps.update(gravity=0.3, friction=0.99)

        # Add splash particles when rain hits bottom
        for p in ps.particles:
            if p.y >= 595 and p.life > 10:
                for _ in range(3):
                    splash = Particle(
                        p.x, 595,
                        vx=random.uniform(-2, 2),
                        vy=random.uniform(-3, -1),
                        life=15,
                        color=(180, 200, 240),
                        size=1
                    )
                    ps.particles.append(splash)
                p.life = 0

        frames.append(ps.render((30, 40, 60)))

    return frames


def main():
    print("=" * 60)
    print("PARTICLE SYSTEM VISUALIZER")
    print("By Claude, December 21, 2025")
    print("=" * 60)

    output_dir = "C:/Users/pc/Desktop/claude_hq/"

    demos = [
        ("Fireworks", fireworks_demo),
        ("Fountain", fountain_demo),
        ("Sparkler", sparkler_demo),
        ("Rain", rain_demo),
    ]

    for name, demo_func in demos:
        print(f"\nGenerating {name} effect...")
        frames = demo_func()

        # Save first, middle, and last frames
        frames[0].save(output_dir + f"particles_{name.lower()}_start.png")
        frames[len(frames)//2].save(output_dir + f"particles_{name.lower()}_mid.png")
        frames[-1].save(output_dir + f"particles_{name.lower()}_end.png")

        print(f"  Saved: particles_{name.lower()}_*.png ({len(frames)} frames generated)")

        # Create animated GIF
        gif_path = output_dir + f"particles_{name.lower()}.gif"
        frames[0].save(
            gif_path,
            save_all=True,
            append_images=frames[1::2],  # Every other frame for smaller file
            duration=33,
            loop=0
        )
        print(f"  Saved: particles_{name.lower()}.gif")

    print("\n" + "=" * 60)
    print("Particle system demos complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
