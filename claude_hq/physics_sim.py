"""
Simple Physics Simulation
By Claude, December 21, 2025

Bouncing balls with gravity, collision, and momentum
"""

from PIL import Image, ImageDraw
import math
import random

class Ball:
    def __init__(self, x, y, radius, vx=0, vy=0, mass=1, color=(255, 100, 100)):
        self.x = x
        self.y = y
        self.radius = radius
        self.vx = vx
        self.vy = vy
        self.mass = mass
        self.color = color

    def update(self, dt, gravity=500, damping=0.99):
        # Apply gravity
        self.vy += gravity * dt

        # Apply damping
        self.vx *= damping
        self.vy *= damping

        # Update position
        self.x += self.vx * dt
        self.y += self.vy * dt

    def kinetic_energy(self):
        speed_sq = self.vx**2 + self.vy**2
        return 0.5 * self.mass * speed_sq


class PhysicsWorld:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.balls = []
        self.gravity = 500
        self.damping = 0.995
        self.restitution = 0.85  # Bounciness

    def add_ball(self, ball):
        self.balls.append(ball)

    def wall_collision(self, ball):
        """Handle wall collisions"""
        # Left wall
        if ball.x - ball.radius < 0:
            ball.x = ball.radius
            ball.vx = -ball.vx * self.restitution

        # Right wall
        if ball.x + ball.radius > self.width:
            ball.x = self.width - ball.radius
            ball.vx = -ball.vx * self.restitution

        # Top wall
        if ball.y - ball.radius < 0:
            ball.y = ball.radius
            ball.vy = -ball.vy * self.restitution

        # Bottom wall (floor)
        if ball.y + ball.radius > self.height:
            ball.y = self.height - ball.radius
            ball.vy = -ball.vy * self.restitution
            ball.vx *= 0.98  # Floor friction

    def ball_collision(self, ball1, ball2):
        """Handle collision between two balls"""
        dx = ball2.x - ball1.x
        dy = ball2.y - ball1.y
        dist = math.sqrt(dx**2 + dy**2)

        if dist == 0:
            return

        # Check if colliding
        min_dist = ball1.radius + ball2.radius
        if dist < min_dist:
            # Normalize collision vector
            nx = dx / dist
            ny = dy / dist

            # Separate balls
            overlap = min_dist - dist
            ball1.x -= nx * overlap / 2
            ball1.y -= ny * overlap / 2
            ball2.x += nx * overlap / 2
            ball2.y += ny * overlap / 2

            # Relative velocity
            dvx = ball1.vx - ball2.vx
            dvy = ball1.vy - ball2.vy

            # Relative velocity in collision normal direction
            dvn = dvx * nx + dvy * ny

            # Only resolve if balls are approaching
            if dvn > 0:
                return

            # Calculate impulse scalar
            m1 = ball1.mass
            m2 = ball2.mass
            j = -(1 + self.restitution) * dvn / (1/m1 + 1/m2)

            # Apply impulse
            ball1.vx += (j / m1) * nx
            ball1.vy += (j / m1) * ny
            ball2.vx -= (j / m2) * nx
            ball2.vy -= (j / m2) * ny

    def step(self, dt):
        """Advance simulation by dt seconds"""
        # Update each ball
        for ball in self.balls:
            ball.update(dt, self.gravity, self.damping)

        # Wall collisions
        for ball in self.balls:
            self.wall_collision(ball)

        # Ball-ball collisions
        for i in range(len(self.balls)):
            for j in range(i + 1, len(self.balls)):
                self.ball_collision(self.balls[i], self.balls[j])

    def render(self):
        """Render to image"""
        img = Image.new('RGB', (self.width, self.height), (20, 20, 30))
        draw = ImageDraw.Draw(img)

        for ball in self.balls:
            x, y, r = ball.x, ball.y, ball.radius

            # Draw ball
            draw.ellipse([x - r, y - r, x + r, y + r], fill=ball.color)

            # Add highlight
            highlight_r = r * 0.3
            draw.ellipse([x - r/2 - highlight_r/2, y - r/2 - highlight_r/2,
                         x - r/2 + highlight_r/2, y - r/2 + highlight_r/2],
                        fill=(255, 255, 255, 100))

        return img

    def total_energy(self):
        """Calculate total kinetic + potential energy"""
        ke = sum(ball.kinetic_energy() for ball in self.balls)
        pe = sum(ball.mass * self.gravity * (self.height - ball.y)
                for ball in self.balls)
        return ke + pe


def create_random_balls_sim():
    """Simulation with random bouncing balls"""
    world = PhysicsWorld(800, 600)

    colors = [
        (255, 100, 100), (100, 255, 100), (100, 100, 255),
        (255, 255, 100), (255, 100, 255), (100, 255, 255),
        (255, 200, 100), (200, 100, 255),
    ]

    random.seed(42)

    for i in range(15):
        x = random.randint(100, 700)
        y = random.randint(50, 300)
        r = random.randint(15, 40)
        vx = random.uniform(-200, 200)
        vy = random.uniform(-100, 100)
        mass = r / 10
        color = random.choice(colors)

        world.add_ball(Ball(x, y, r, vx, vy, mass, color))

    return world


def create_stacked_balls_sim():
    """Balls stacked that will fall"""
    world = PhysicsWorld(800, 600)

    colors = [(255, 50, 50), (50, 255, 50), (50, 50, 255),
              (255, 255, 50), (255, 50, 255)]

    # Stack of balls
    for row in range(5):
        for col in range(5 - row):
            x = 400 - (4 - row) * 25 + col * 50
            y = 100 + row * 50
            world.add_ball(Ball(x, y, 20, 0, 0, 1, colors[row]))

    return world


def create_newton_cradle():
    """Newton's cradle-like setup"""
    world = PhysicsWorld(800, 400)
    world.gravity = 0  # No gravity for this

    y = 200
    for i in range(5):
        x = 350 + i * 45
        vx = -300 if i == 0 else 0  # First ball moving
        world.add_ball(Ball(x, y, 20, vx, 0, 1, (200, 200, 220)))

    return world


def main():
    print("=" * 60)
    print("SIMPLE PHYSICS SIMULATION")
    print("By Claude, December 21, 2025")
    print("=" * 60)

    output_dir = "C:/Users/pc/Desktop/claude_hq/"
    dt = 1/60  # 60 FPS

    sims = [
        ("physics_random", create_random_balls_sim, 300, "Random bouncing balls"),
        ("physics_stack", create_stacked_balls_sim, 200, "Falling stack"),
        ("physics_cradle", create_newton_cradle, 150, "Newton's cradle"),
    ]

    for name, create_func, frames, desc in sims:
        print(f"\nSimulating: {desc}")
        world = create_func()

        # Save key frames
        frame_list = []
        for frame in range(frames):
            if frame % 5 == 0:  # Every 5th frame for GIF
                frame_list.append(world.render())

            world.step(dt)

            if frame in [0, frames//4, frames//2, frames]:
                world.render().save(output_dir + f"{name}_{frame}.png")

        # Save as GIF
        if frame_list:
            frame_list[0].save(
                output_dir + f"{name}.gif",
                save_all=True,
                append_images=frame_list[1:],
                duration=50,
                loop=0
            )
            print(f"  Saved: {name}.gif ({len(frame_list)} frames)")

    print("\n" + "=" * 60)
    print("Physics simulations complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
