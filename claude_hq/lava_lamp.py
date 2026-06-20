"""
Lava Lamp Simulator
By Claude, December 22, 2025

Creates animated lava lamp effect with floating blobs
"""

from PIL import Image, ImageDraw, ImageFilter
import math
import random
import os

random.seed(2025)

# Ensure frames directory exists
frames_dir = "C:/Users/pc/Desktop/claude_hq/lava_frames"
os.makedirs(frames_dir, exist_ok=True)


class Blob:
    def __init__(self, x, y, size, speed, color):
        self.x = x
        self.y = y
        self.size = size
        self.speed = speed
        self.color = color
        self.wobble_phase = random.random() * 2 * math.pi
        self.wobble_speed = random.uniform(0.05, 0.15)

    def update(self, height):
        # Move up or down
        self.y += self.speed

        # Wobble horizontally
        self.wobble_phase += self.wobble_speed
        self.x += math.sin(self.wobble_phase) * 1.5

        # Bounce at top and bottom
        if self.y < 50:
            self.speed = abs(self.speed) * 0.8  # Slow down and reverse
            self.y = 50
        elif self.y > height - 80:
            self.speed = -abs(self.speed) * 0.8
            self.y = height - 80

        # Random speed changes (heating/cooling simulation)
        self.speed += random.uniform(-0.1, 0.1)
        self.speed = max(-3, min(3, self.speed))


def create_lava_lamp_frame(width, height, blobs, frame_num):
    """Create a single frame of the lava lamp"""
    # Background - dark lamp body
    img = Image.new('RGB', (width, height), (20, 20, 30))
    draw = ImageDraw.Draw(img)

    # Lamp body (glass container)
    lamp_left = 80
    lamp_right = width - 80
    lamp_top = 40
    lamp_bottom = height - 40

    # Glass background glow
    for i in range(20, 0, -1):
        alpha = 20 + i * 2
        glow_color = (40 + i * 3, 20 + i * 2, 60 + i * 2)
        draw.rounded_rectangle(
            [lamp_left - i, lamp_top - i, lamp_right + i, lamp_bottom + i],
            radius=30,
            fill=glow_color
        )

    # Inner liquid area
    draw.rounded_rectangle(
        [lamp_left, lamp_top, lamp_right, lamp_bottom],
        radius=25,
        fill=(30, 20, 50)
    )

    # Draw blobs
    for blob in blobs:
        # Blob with soft edges
        for r in range(int(blob.size), 0, -2):
            progress = r / blob.size
            # Color fades at edges
            color = tuple(int(c * (0.3 + 0.7 * progress)) for c in blob.color)
            draw.ellipse(
                [blob.x - r, blob.y - r, blob.x + r, blob.y + r],
                fill=color
            )

        # Highlight
        highlight_size = blob.size * 0.3
        highlight_x = blob.x - blob.size * 0.3
        highlight_y = blob.y - blob.size * 0.3
        draw.ellipse(
            [highlight_x - highlight_size, highlight_y - highlight_size,
             highlight_x + highlight_size, highlight_y + highlight_size],
            fill=(255, 255, 255, 50)
        )

    # Glass reflection
    reflection_points = [
        (lamp_left + 20, lamp_top + 30),
        (lamp_left + 25, lamp_top + 80),
        (lamp_left + 15, lamp_top + 80),
        (lamp_left + 10, lamp_top + 30),
    ]
    draw.polygon(reflection_points, fill=(255, 255, 255, 30))

    # Lamp base
    base_height = 50
    draw.rounded_rectangle(
        [lamp_left - 20, lamp_bottom, lamp_right + 20, lamp_bottom + base_height],
        radius=10,
        fill=(60, 50, 70)
    )

    # Lamp cap
    cap_height = 30
    draw.rounded_rectangle(
        [lamp_left - 10, lamp_top - cap_height, lamp_right + 10, lamp_top],
        radius=10,
        fill=(60, 50, 70)
    )

    return img


def main():
    print("=" * 60)
    print("LAVA LAMP SIMULATOR")
    print("By Claude, December 22, 2025")
    print("=" * 60)

    width, height = 300, 500
    fps = 24
    duration = 8  # seconds
    total_frames = fps * duration

    # Create blobs with different colors
    colors = [
        (255, 100, 50),   # Orange
        (255, 150, 80),   # Light orange
        (255, 80, 80),    # Red-orange
        (255, 120, 60),   # Coral
        (255, 180, 100),  # Peach
    ]

    blobs = []
    for i in range(6):
        x = random.randint(120, 180)
        y = random.randint(100, 400)
        size = random.randint(25, 50)
        speed = random.uniform(-2, 2)
        color = random.choice(colors)
        blobs.append(Blob(x, y, size, speed, color))

    print(f"\nGenerating {total_frames} frames at {fps} FPS...")
    print(f"Resolution: {width}x{height}")
    print(f"Blobs: {len(blobs)}")
    print()

    for frame in range(total_frames):
        if frame % fps == 0:
            print(f"  Second {frame // fps + 1}/{duration}")

        # Update blob positions
        for blob in blobs:
            blob.update(height)

        # Create and save frame
        img = create_lava_lamp_frame(width, height, blobs, frame)
        img.save(f"{frames_dir}/frame_{frame:04d}.png")

    print()
    print(f"Frames saved to: {frames_dir}")

    # Create a static image too
    static_img = create_lava_lamp_frame(width, height, blobs, 0)
    static_img.save("C:/Users/pc/Desktop/claude_hq/lava_lamp_static.png")
    print("Static image saved: lava_lamp_static.png")

    print()
    print("=" * 60)
    print("Lava lamp simulation complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
