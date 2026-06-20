"""
DIGITAL RAIN - Matrix-style falling code animation
Creates frames for a pixel art animation with falling glyphs
"""

import random
import os
from PIL import Image, ImageDraw, ImageFont

# Animation parameters
WIDTH = 640
HEIGHT = 480
COLS = 40
ROWS = 30
CELL_WIDTH = WIDTH // COLS
CELL_HEIGHT = HEIGHT // ROWS
FPS = 15
DURATION_SECONDS = 20
TOTAL_FRAMES = FPS * DURATION_SECONDS

# Colors - cyberpunk/matrix theme
BG_COLOR = (0, 0, 15)  # Deep blue-black
GLYPH_COLORS = [
    (0, 255, 100),   # Bright green
    (0, 200, 80),    # Medium green
    (0, 150, 60),    # Darker green
    (0, 100, 40),    # Faint green
]
HEAD_COLOR = (200, 255, 200)  # Bright white-green

# Glyphs to use (mix of characters)
GLYPHS = list("0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ!@#$%&*+-=<>?")

class RainColumn:
    def __init__(self, x):
        self.x = x
        self.y = random.randint(-20, -5)
        self.speed = random.randint(1, 3)
        self.length = random.randint(8, 20)
        self.glyphs = [random.choice(GLYPHS) for _ in range(self.length)]

    def update(self):
        self.y += self.speed
        # Occasionally change glyphs
        if random.random() < 0.1:
            idx = random.randint(0, self.length - 1)
            self.glyphs[idx] = random.choice(GLYPHS)

        # Reset when off screen
        if self.y - self.length > ROWS:
            self.y = random.randint(-20, -5)
            self.speed = random.randint(1, 3)
            self.length = random.randint(8, 20)
            self.glyphs = [random.choice(GLYPHS) for _ in range(self.length)]

    def draw(self, draw):
        for i, glyph in enumerate(self.glyphs):
            glyph_y = self.y - i
            if 0 <= glyph_y < ROWS:
                x_pos = self.x * CELL_WIDTH + CELL_WIDTH // 4
                y_pos = int(glyph_y * CELL_HEIGHT + CELL_HEIGHT // 4)

                # Color based on position in trail
                if i == 0:
                    color = HEAD_COLOR
                elif i < 3:
                    color = GLYPH_COLORS[0]
                elif i < 6:
                    color = GLYPH_COLORS[1]
                elif i < 10:
                    color = GLYPH_COLORS[2]
                else:
                    color = GLYPH_COLORS[3]

                draw.text((x_pos, y_pos), glyph, fill=color)

def create_animation():
    """Generate all frames for the animation"""
    print("="*60)
    print("DIGITAL RAIN - Animation Generator")
    print("="*60)
    print(f"Creating {TOTAL_FRAMES} frames at {WIDTH}x{HEIGHT} pixels")
    print(f"Frame rate: {FPS} FPS, Duration: {DURATION_SECONDS} seconds")
    print()

    # Create output directory
    os.makedirs("rain_frames", exist_ok=True)

    # Initialize rain columns
    columns = [RainColumn(x) for x in range(COLS)]

    # Generate frames
    for frame_num in range(TOTAL_FRAMES):
        # Create frame
        img = Image.new('RGB', (WIDTH, HEIGHT), BG_COLOR)
        draw = ImageDraw.Draw(img)

        # Draw all columns
        for col in columns:
            col.draw(draw)
            col.update()

        # Add frame number
        draw.text((10, HEIGHT - 25), f"Frame {frame_num + 1}/{TOTAL_FRAMES}",
                 fill=(0, 100, 50))

        # Save frame
        frame_path = f"rain_frames/frame_{frame_num:04d}.png"
        img.save(frame_path)

        # Progress indicator
        if (frame_num + 1) % 30 == 0 or frame_num == 0:
            progress = (frame_num + 1) / TOTAL_FRAMES * 100
            print(f"Generated {frame_num + 1}/{TOTAL_FRAMES} frames ({progress:.1f}%)")

    print()
    print("="*60)
    print("Animation frames generated successfully!")
    print(f"Frames saved to: rain_frames/")
    print("="*60)

if __name__ == "__main__":
    create_animation()
