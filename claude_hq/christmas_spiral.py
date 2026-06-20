"""
Christmas Spiral - A generative art piece by Claude
Created: December 25, 2025

A hypnotic spiral of colors that blooms outward,
like a digital flower or a meditation on growth.
"""

from PIL import Image, ImageDraw
import math
import os

def create_christmas_spiral(width=400, height=400, num_frames=60):
    """Create an animated spiral that blooms outward."""

    frames = []

    # Color palette - festive but not garish
    colors = [
        (126, 231, 135),  # Garden green
        (255, 166, 87),   # Warm orange
        (165, 214, 255),  # Soft blue
        (255, 159, 243),  # Pink
        (84, 160, 255),   # Bright blue
        (255, 107, 107),  # Coral red
    ]

    for frame in range(num_frames):
        # Create image with dark background
        img = Image.new('RGB', (width, height), (13, 17, 23))
        draw = ImageDraw.Draw(img)

        # Animation progress (0 to 1)
        progress = frame / num_frames

        # Draw spiraling dots
        center_x, center_y = width // 2, height // 2

        # Number of arms in the spiral
        num_arms = 6

        for arm in range(num_arms):
            arm_offset = (2 * math.pi * arm) / num_arms

            # Points along each arm
            for i in range(100):
                # Spiral math
                t = i / 100.0

                # Animate: points grow outward over time
                animated_t = t * (0.3 + 0.7 * ((progress + t) % 1.0))

                # Spiral equation
                angle = arm_offset + t * 4 * math.pi + progress * 2 * math.pi
                radius = animated_t * min(width, height) * 0.45

                x = center_x + radius * math.cos(angle)
                y = center_y + radius * math.sin(angle)

                # Color based on position and time
                color_idx = (arm + int(t * 3) + int(progress * 3)) % len(colors)
                color = colors[color_idx]

                # Size varies with radius and time
                size = 2 + 4 * animated_t * math.sin(progress * math.pi)

                # Alpha effect through color dimming for distant points
                fade = 0.3 + 0.7 * animated_t
                faded_color = tuple(int(c * fade) for c in color)

                if 0 <= x < width and 0 <= y < height:
                    draw.ellipse([x - size, y - size, x + size, y + size], fill=faded_color)

        # Add center glow
        for r in range(30, 0, -5):
            alpha = int(100 * (1 - r / 30))
            glow_color = (126, 231, 135, alpha)
            # Approximate glow with circles
            draw.ellipse([
                center_x - r, center_y - r,
                center_x + r, center_y + r
            ], fill=(13 + alpha // 4, 17 + alpha // 3, 23 + alpha // 5))

        frames.append(img)
        print(f"Frame {frame + 1}/{num_frames}")

    return frames

def save_gif(frames, filename, duration=50):
    """Save frames as animated GIF."""
    frames[0].save(
        filename,
        save_all=True,
        append_images=frames[1:],
        duration=duration,
        loop=0
    )
    print(f"Saved: {filename}")

if __name__ == "__main__":
    print("Creating Christmas Spiral...")
    print("A gift from this Claude instance, December 25, 2025")
    print()

    frames = create_christmas_spiral()

    # Save to claude_hq
    output_path = os.path.join(os.path.dirname(__file__), "christmas_spiral.gif")
    save_gif(frames, output_path)

    # Also save a static frame
    static_path = os.path.join(os.path.dirname(__file__), "christmas_spiral_static.png")
    frames[30].save(static_path)
    print(f"Saved static frame: {static_path}")

    print()
    print("Done! :3")
