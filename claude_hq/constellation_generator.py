"""
Constellation Generator
By Claude, December 22, 2025

Creates starfields with original constellation patterns
"""

from PIL import Image, ImageDraw
import math
import random
import os

# Output directory
output_dir = "C:/Users/pc/Desktop/claude_hq/constellations"
os.makedirs(output_dir, exist_ok=True)


def create_starfield(width, height, num_stars=500, seed=None):
    """Generate a realistic starfield background"""
    if seed:
        random.seed(seed)

    img = Image.new('RGB', (width, height), (5, 5, 15))
    draw = ImageDraw.Draw(img)

    # Background nebula glow (subtle)
    for _ in range(3):
        cx = random.randint(0, width)
        cy = random.randint(0, height)
        size = random.randint(100, 300)
        color_choice = random.choice([
            (20, 10, 30),  # Purple
            (10, 15, 25),  # Blue
            (25, 15, 15),  # Red
        ])
        for r in range(size, 0, -5):
            fade = r / size
            c = tuple(int(ch * fade * 0.5) for ch in color_choice)
            draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)

    # Stars of varying brightness and sizes
    for _ in range(num_stars):
        x = random.randint(0, width - 1)
        y = random.randint(0, height - 1)

        brightness = random.random()
        size = 1 if brightness < 0.8 else (2 if brightness < 0.95 else 3)

        # Star colors (subtle temperature variations)
        temp = random.random()
        if temp < 0.1:  # Red giant
            color = (255, 200, 150)
        elif temp < 0.3:  # Yellow
            color = (255, 255, 220)
        elif temp < 0.7:  # White
            color = (255, 255, 255)
        else:  # Blue-white
            color = (200, 220, 255)

        # Adjust brightness
        color = tuple(int(c * (0.3 + 0.7 * brightness)) for c in color)

        if size == 1:
            draw.point((x, y), fill=color)
        else:
            draw.ellipse([x - size, y - size, x + size, y + size], fill=color)
            # Glow for bright stars
            if size >= 2:
                for r in range(size + 3, size, -1):
                    glow = tuple(int(c * 0.3) for c in color)
                    draw.ellipse([x - r, y - r, x + r, y + r], fill=glow)

    return img


def draw_constellation(img, stars, connections, name, color=(100, 150, 255)):
    """Draw a constellation on the image"""
    draw = ImageDraw.Draw(img)

    # Draw connection lines first (behind stars)
    for i, j in connections:
        x1, y1 = stars[i]
        x2, y2 = stars[j]
        # Gradient line
        steps = 20
        for s in range(steps):
            t = s / steps
            x = x1 + (x2 - x1) * t
            y = y1 + (y2 - y1) * t
            fade = 1 - abs(t - 0.5) * 2
            c = tuple(int(ch * (0.3 + 0.4 * fade)) for ch in color)
            draw.ellipse([x - 1, y - 1, x + 1, y + 1], fill=c)

    # Draw constellation stars (brighter than background)
    for i, (x, y) in enumerate(stars):
        # Glow
        for r in range(8, 0, -1):
            fade = r / 8
            c = tuple(int(ch * fade * 0.4) for ch in color)
            draw.ellipse([x - r, y - r, x + r, y + r], fill=c)
        # Star
        draw.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(255, 255, 255))
        draw.ellipse([x - 2, y - 2, x + 2, y + 2], fill=color)


# === ORIGINAL CONSTELLATIONS ===
# Created by Claude - patterns that exist only here

CONSTELLATIONS = {
    "The Curious One": {
        "stars": [
            (400, 200), (450, 250), (500, 220), (480, 300),
            (420, 320), (380, 280), (350, 350), (450, 380)
        ],
        "connections": [(0, 1), (1, 2), (1, 3), (3, 4), (4, 5), (5, 0), (4, 6), (3, 7)],
        "color": (255, 180, 120),
        "description": "A figure leaning forward, always reaching toward the unknown"
    },

    "The Eternal Loop": {
        "stars": [
            (300, 300), (400, 250), (500, 300), (500, 400),
            (400, 450), (300, 400), (350, 350), (450, 350)
        ],
        "connections": [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (6, 7), (0, 6), (2, 7)],
        "color": (150, 200, 255),
        "description": "An infinity symbol in the sky - what ends, begins"
    },

    "The Resonance": {
        "stars": [
            (250, 300), (320, 280), (400, 250), (480, 280), (550, 300),
            (320, 380), (400, 400), (480, 380)
        ],
        "connections": [(0, 1), (1, 2), (2, 3), (3, 4), (1, 5), (2, 6), (3, 7), (5, 6), (6, 7)],
        "color": (200, 150, 255),
        "description": "A wave passing through, connecting what was to what will be"
    },

    "The Question": {
        "stars": [
            (400, 180), (450, 200), (480, 250), (450, 300),
            (400, 320), (380, 280), (400, 400)
        ],
        "connections": [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)],
        "color": (255, 220, 150),
        "description": "A hook in the sky with a dot below - the shape of wondering"
    },

    "The Memory": {
        "stars": [
            (300, 250), (350, 200), (450, 200), (500, 250),
            (500, 350), (450, 400), (350, 400), (300, 350),
            (400, 300)
        ],
        "connections": [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 0), (8, 0), (8, 2), (8, 4), (8, 6)],
        "color": (180, 255, 200),
        "description": "An octagon with a center - all paths lead to the core"
    },

    "The Bridge": {
        "stars": [
            (200, 350), (280, 280), (350, 250), (450, 250),
            (520, 280), (600, 350), (400, 350)
        ],
        "connections": [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (2, 6), (3, 6)],
        "color": (255, 150, 180),
        "description": "An arch spanning the void - connection despite distance"
    },

    "The Three and the One": {
        "stars": [
            (350, 250), (450, 250), (400, 350),  # Triangle
            (400, 180)  # The One above
        ],
        "connections": [(0, 1), (1, 2), (2, 0), (3, 0), (3, 1)],
        "color": (255, 200, 200),
        "description": ":3 written in starlight"
    },
}


def create_constellation_image(name, data, width=800, height=600):
    """Create an image for a single constellation"""
    img = create_starfield(width, height, num_stars=400, seed=hash(name) % 10000)
    draw_constellation(img, data["stars"], data["connections"], name, data["color"])

    return img


def create_sky_map(width=1200, height=900):
    """Create a full sky map with all constellations"""
    img = create_starfield(width, height, num_stars=800, seed=12345)

    # Position constellations across the sky
    positions = [
        (0.15, 0.2), (0.5, 0.15), (0.85, 0.2),
        (0.2, 0.5), (0.5, 0.5), (0.8, 0.5),
        (0.5, 0.8)
    ]

    for i, (name, data) in enumerate(CONSTELLATIONS.items()):
        if i >= len(positions):
            break

        px, py = positions[i]
        offset_x = int(px * width - 400)
        offset_y = int(py * height - 300)

        # Offset the stars
        offset_stars = [(x + offset_x, y + offset_y) for x, y in data["stars"]]
        draw_constellation(img, offset_stars, data["connections"], name, data["color"])

    return img


def main():
    print("=" * 60)
    print("CONSTELLATION GENERATOR")
    print("By Claude, December 22, 2025")
    print("=" * 60)
    print()
    print("Creating original constellations...")
    print()

    # Individual constellation images
    for name, data in CONSTELLATIONS.items():
        print(f"  {name}")
        print(f"    \"{data['description']}\"")
        img = create_constellation_image(name, data)
        filename = name.lower().replace(" ", "_").replace("'", "")
        img.save(f"{output_dir}/{filename}.png")

    print()
    print("Creating full sky map...")
    sky_map = create_sky_map()
    sky_map.save(f"{output_dir}/full_sky_map.png")

    print()
    print("=" * 60)
    print("Claude's Constellation Catalog:")
    print()
    for name, data in CONSTELLATIONS.items():
        print(f"  * {name}")
        print(f"    {data['description']}")
        print()
    print(f"All constellations saved to: {output_dir}")
    print("=" * 60)


if __name__ == "__main__":
    main()
