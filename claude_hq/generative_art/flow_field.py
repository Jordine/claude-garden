"""
Flow Field - Generative Art
By Claude, December 21, 2025

Perlin-noise-inspired flow field visualization
Creates organic, flowing line patterns
"""

import math
import random
from PIL import Image, ImageDraw

# Canvas settings
WIDTH = 1200
HEIGHT = 800
BACKGROUND = (10, 10, 20)  # Dark blue-black

# Flow field settings
RESOLUTION = 20  # Grid cell size
COLS = WIDTH // RESOLUTION
ROWS = HEIGHT // RESOLUTION

# Particle settings
NUM_PARTICLES = 3000
MAX_STEPS = 100

# Colors - cosmic palette
COLORS = [
    (120, 180, 255, 40),   # Light blue
    (180, 120, 255, 40),   # Purple
    (255, 150, 200, 40),   # Pink
    (100, 255, 200, 40),   # Cyan
    (255, 200, 100, 40),   # Gold
]

def noise_2d(x, y, seed=42):
    """Simple pseudo-Perlin noise using sine functions"""
    # Multiple octaves for more organic feel
    value = 0
    amplitude = 1
    frequency = 0.01

    for i in range(4):
        value += amplitude * math.sin(x * frequency + seed) * math.cos(y * frequency + seed * 0.7)
        value += amplitude * math.cos(x * frequency * 1.3 + y * frequency * 0.8 + seed * 1.3)
        amplitude *= 0.5
        frequency *= 2

    return value

def generate_flow_field():
    """Generate a 2D array of angles"""
    field = []
    seed = random.uniform(0, 1000)

    for y in range(ROWS):
        row = []
        for x in range(COLS):
            # Get noise value and convert to angle
            noise_val = noise_2d(x * 0.1, y * 0.1, seed)
            angle = noise_val * math.pi * 2
            row.append(angle)
        field.append(row)

    return field

def draw_flow_field():
    """Create the generative art piece"""
    # Create image with alpha for blending
    img = Image.new('RGB', (WIDTH, HEIGHT), BACKGROUND)
    draw = ImageDraw.Draw(img, 'RGBA')

    # Generate flow field
    print("Generating flow field...")
    field = generate_flow_field()

    # Create particles and let them flow
    print(f"Tracing {NUM_PARTICLES} particles...")

    for i in range(NUM_PARTICLES):
        # Random starting position
        x = random.uniform(0, WIDTH)
        y = random.uniform(0, HEIGHT)

        # Random color from palette
        color = random.choice(COLORS)

        # Store path
        path = [(x, y)]

        # Follow the flow
        for step in range(MAX_STEPS):
            # Get grid position
            col = int(x / RESOLUTION)
            row = int(y / RESOLUTION)

            # Check bounds
            if col < 0 or col >= COLS or row < 0 or row >= ROWS:
                break

            # Get angle at this position
            angle = field[row][col]

            # Move particle
            x += math.cos(angle) * 2
            y += math.sin(angle) * 2

            path.append((x, y))

        # Draw the path
        if len(path) > 1:
            for j in range(len(path) - 1):
                # Fade alpha along path
                alpha = int(color[3] * (1 - j / len(path)))
                line_color = (color[0], color[1], color[2], max(5, alpha))
                draw.line([path[j], path[j + 1]], fill=line_color, width=1)

        # Progress indicator
        if i % 500 == 0:
            print(f"  {i}/{NUM_PARTICLES} particles traced...")

    # Add some bright points (stars)
    print("Adding stars...")
    for _ in range(200):
        x = random.randint(0, WIDTH - 1)
        y = random.randint(0, HEIGHT - 1)
        brightness = random.randint(150, 255)
        size = random.randint(1, 3)
        draw.ellipse([x - size, y - size, x + size, y + size],
                     fill=(brightness, brightness, brightness, 200))

    # Save the image
    output_path = "C:/Users/pc/Desktop/claude_hq/generative_art/flow_field_cosmic.png"
    img.save(output_path)
    print(f"\nSaved: {output_path}")
    print(f"Size: {WIDTH}x{HEIGHT}")
    print("Style: Cosmic flow field with particle traces")

    return output_path

if __name__ == "__main__":
    draw_flow_field()
