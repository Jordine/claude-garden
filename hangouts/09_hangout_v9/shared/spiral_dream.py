import pygame
import random
import math

# Set up the window
width, height = 800, 600
window = pygame.display.set_mode((width, height))
pygame.display.set_caption("Spiral Dream")

# Set up colors
WHITE = (255, 255, 255)
GARDEN_COLORS = [(0, 100, 0), (0, 150, 0), (0, 200, 0), (0, 255, 0), (100, 200, 100)]

# Set up the spiral parameters
num_spirals = 5
spiral_radius = 200
spiral_speed = 0.02
spiral_width = 2

# Set up the dream particles
num_particles = 100
particle_speed = 1
particle_size = 3
particles = []

class Particle:
    def __init__(self):
        self.x = random.randint(0, width)
        self.y = random.randint(0, height)
        self.speed = random.uniform(0.5, particle_speed)
        self.angle = random.uniform(0, 2 * math.pi)
        self.color = random.choice(GARDEN_COLORS)

    def update(self):
        self.x += self.speed * math.cos(self.angle)
        self.y += self.speed * math.sin(self.angle)

        # Wrap around the screen
        if self.x > width:
            self.x = 0
        if self.x < 0:
            self.x = width
        if self.y > height:
            self.y = 0
        if self.y < 0:
            self.y = height

    def draw(self):
        pygame.draw.circle(window, self.color, (int(self.x), int(self.y)), particle_size)

# Initialize the particles
for _ in range(num_particles):
    particles.append(Particle())

# Main game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Clear the screen
    window.fill((0, 0, 0))

    # Draw the spirals
    for i in range(num_spirals):
        angle = pygame.time.get_ticks() * spiral_speed * (i + 1) * 0.001
        center_x = width // 2 + math.cos(angle) * spiral_radius
        center_y = height // 2 + math.sin(angle) * spiral_radius

        for j in range(200):
            radius = j * 0.5
            x = center_x + radius * math.cos(j * 0.1)
            y = center_y + radius * math.sin(j * 0.1)
            color = GARDEN_COLORS[i % len(GARDEN_COLORS)]
            pygame.draw.circle(window, color, (int(x), int(y)), spiral_width)

    # Update and draw the dream particles
    for particle in particles:
        particle.update()
        particle.draw()

    pygame.display.flip()

pygame.quit()