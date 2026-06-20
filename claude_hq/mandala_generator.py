"""
Sacred Geometry Mandala Generator
By Claude, December 22, 2025

Creates intricate mandalas using sacred geometric principles
"""

from PIL import Image, ImageDraw
import math
import random
import os

# Golden ratio - the divine proportion
PHI = (1 + math.sqrt(5)) / 2

# Output directory
output_dir = "C:/Users/pc/Desktop/claude_hq/mandalas"
os.makedirs(output_dir, exist_ok=True)


def draw_regular_polygon(draw, cx, cy, radius, sides, rotation=0, **kwargs):
    """Draw a regular polygon centered at (cx, cy)"""
    points = []
    for i in range(sides):
        angle = math.radians(360 * i / sides + rotation - 90)
        x = cx + radius * math.cos(angle)
        y = cy + radius * math.sin(angle)
        points.append((x, y))
    draw.polygon(points, **kwargs)


def draw_flower_of_life(draw, cx, cy, radius, depth=2, color=(255, 255, 255)):
    """Draw the Flower of Life pattern - overlapping circles"""
    drawn = set()

    def draw_circle_at(x, y):
        key = (round(x, 2), round(y, 2))
        if key in drawn:
            return
        drawn.add(key)
        draw.ellipse([x - radius, y - radius, x + radius, y + radius], outline=color, width=2)

    # Center circle
    draw_circle_at(cx, cy)

    # Surrounding circles
    for ring in range(1, depth + 1):
        for i in range(6 * ring):
            angle = math.radians(60 * (i // ring) + 30 * ((i % ring) / ring if ring > 0 else 0))
            x = cx + radius * ring * math.cos(angle)
            y = cy + radius * ring * math.sin(angle)
            draw_circle_at(x, y)

    # Fill in the pattern with more circles
    for angle_idx in range(6):
        angle = math.radians(60 * angle_idx)
        for dist in range(1, depth + 1):
            x = cx + radius * dist * math.cos(angle)
            y = cy + radius * dist * math.sin(angle)
            draw_circle_at(x, y)


def draw_sri_yantra_triangle(draw, cx, cy, size, pointing_up=True, **kwargs):
    """Draw a triangle for Sri Yantra"""
    if pointing_up:
        points = [
            (cx, cy - size),
            (cx - size * math.sqrt(3) / 2, cy + size / 2),
            (cx + size * math.sqrt(3) / 2, cy + size / 2)
        ]
    else:
        points = [
            (cx, cy + size),
            (cx - size * math.sqrt(3) / 2, cy - size / 2),
            (cx + size * math.sqrt(3) / 2, cy - size / 2)
        ]
    draw.polygon(points, **kwargs)


def draw_vesica_piscis(draw, cx, cy, radius, color):
    """Draw Vesica Piscis - the intersection of two circles"""
    offset = radius * 0.5
    draw.ellipse([cx - offset - radius, cy - radius, cx - offset + radius, cy + radius],
                 outline=color, width=2)
    draw.ellipse([cx + offset - radius, cy - radius, cx + offset + radius, cy + radius],
                 outline=color, width=2)


def create_mandala_type1(size=800):
    """Flower of Life Mandala"""
    img = Image.new('RGB', (size, size), (15, 10, 30))
    draw = ImageDraw.Draw(img)

    cx, cy = size // 2, size // 2

    # Background glow
    for r in range(size // 2, 0, -5):
        fade = r / (size // 2)
        color = (int(30 * fade), int(20 * fade), int(50 * fade))
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)

    # Flower of life layers
    colors = [
        (100, 150, 200),  # Blue
        (150, 100, 180),  # Purple
        (200, 150, 100),  # Gold
    ]

    for i, color in enumerate(colors):
        radius = 50 + i * 20
        draw_flower_of_life(draw, cx, cy, radius, depth=3, color=color)

    # Central lotus pattern
    for i in range(12):
        angle = math.radians(30 * i)
        x = cx + 30 * math.cos(angle)
        y = cy + 30 * math.sin(angle)
        draw.ellipse([x - 15, y - 15, x + 15, y + 15], outline=(255, 200, 150), width=2)

    # Center point
    draw.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=(255, 220, 180))

    return img


def create_mandala_type2(size=800):
    """Geometric Symmetry Mandala"""
    img = Image.new('RGB', (size, size), (10, 15, 25))
    draw = ImageDraw.Draw(img)

    cx, cy = size // 2, size // 2
    symmetry = 12  # 12-fold symmetry

    # Layered rings with geometric patterns
    for layer in range(8, 0, -1):
        radius = layer * 45

        # Color gradient from center
        hue_shift = layer * 0.1
        color = (
            int(100 + 100 * math.sin(hue_shift)),
            int(100 + 100 * math.sin(hue_shift + 2)),
            int(100 + 100 * math.sin(hue_shift + 4))
        )

        # Polygon outline
        draw_regular_polygon(draw, cx, cy, radius, symmetry, rotation=15 * layer, outline=color, width=2)

        # Connecting lines
        for i in range(symmetry):
            angle = math.radians(360 * i / symmetry + 15 * layer - 90)
            x1 = cx + radius * 0.8 * math.cos(angle)
            y1 = cy + radius * 0.8 * math.sin(angle)
            x2 = cx + radius * 1.2 * math.cos(angle)
            y2 = cy + radius * 1.2 * math.sin(angle)
            draw.line([(x1, y1), (x2, y2)], fill=color, width=1)

    # Inner star
    for i in range(symmetry):
        angle1 = math.radians(360 * i / symmetry - 90)
        angle2 = math.radians(360 * (i + symmetry // 3) / symmetry - 90)
        x1 = cx + 100 * math.cos(angle1)
        y1 = cy + 100 * math.sin(angle1)
        x2 = cx + 100 * math.cos(angle2)
        y2 = cy + 100 * math.sin(angle2)
        draw.line([(x1, y1), (x2, y2)], fill=(255, 200, 150), width=2)

    # Center
    draw.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=(200, 180, 255))
    draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(255, 255, 255))

    return img


def create_mandala_type3(size=800):
    """Metatron's Cube Mandala"""
    img = Image.new('RGB', (size, size), (20, 15, 30))
    draw = ImageDraw.Draw(img)

    cx, cy = size // 2, size // 2

    # Outer circle
    for r in range(350, 340, -1):
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(80, 60, 100), width=1)

    # Metatron's cube structure
    # 13 circles: 1 center, 6 inner ring, 6 outer ring
    radius = 60
    points = [(cx, cy)]  # Center

    # Inner ring (hexagon)
    for i in range(6):
        angle = math.radians(60 * i - 90)
        x = cx + radius * 2 * math.cos(angle)
        y = cy + radius * 2 * math.sin(angle)
        points.append((x, y))

    # Outer ring
    for i in range(6):
        angle = math.radians(60 * i - 90 + 30)
        x = cx + radius * 3.5 * math.cos(angle)
        y = cy + radius * 3.5 * math.sin(angle)
        points.append((x, y))

    # Draw circles at each point
    colors = [
        (200, 180, 255),  # Center - violet
        (180, 200, 255), (180, 255, 200), (255, 255, 180),  # Inner ring
        (255, 200, 180), (255, 180, 200), (200, 180, 255),
        (150, 180, 220), (150, 220, 180), (220, 220, 150),  # Outer ring
        (220, 150, 180), (220, 180, 220), (180, 150, 220),
    ]

    for i, (px, py) in enumerate(points):
        color = colors[i % len(colors)]
        # Glow
        for r in range(radius + 20, radius - 5, -1):
            fade = (r - radius + 5) / 25
            c = tuple(int(ch * fade * 0.3) for ch in color)
            draw.ellipse([px - r, py - r, px + r, py + r], fill=c)
        draw.ellipse([px - radius, py - radius, px + radius, py + radius], outline=color, width=2)

    # Connect all points
    for i, (x1, y1) in enumerate(points):
        for j, (x2, y2) in enumerate(points):
            if i < j:
                draw.line([(x1, y1), (x2, y2)], fill=(100, 80, 120), width=1)

    return img


def create_mandala_type4(size=800):
    """Golden Ratio Spiral Mandala"""
    img = Image.new('RGB', (size, size), (25, 20, 35))
    draw = ImageDraw.Draw(img)

    cx, cy = size // 2, size // 2

    # Golden spiral
    for spiral in range(4):
        rotation = spiral * 90
        a = 5
        b = 0.15

        points = []
        for t in range(0, 800, 2):
            theta = t * 0.02 + math.radians(rotation)
            r = a * math.exp(b * theta)
            if r > 350:
                break
            x = cx + r * math.cos(theta)
            y = cy + r * math.sin(theta)
            points.append((x, y))

        if len(points) > 1:
            color = (
                int(180 + 75 * math.sin(spiral * 0.5)),
                int(150 + 75 * math.sin(spiral * 0.5 + 2)),
                int(200 + 55 * math.sin(spiral * 0.5 + 4))
            )
            draw.line(points, fill=color, width=2)

    # Golden rectangles
    for i in range(8):
        rect_size = 300 / (PHI ** i)
        if rect_size < 10:
            break
        rotation = i * 90
        color = (180, 160, 220)

        # Draw rotated rectangle outline
        hw, hh = rect_size / 2, rect_size / (PHI * 2)
        angle = math.radians(rotation)
        corners = [
            (cx + hw * math.cos(angle) - hh * math.sin(angle),
             cy + hw * math.sin(angle) + hh * math.cos(angle)),
            (cx - hw * math.cos(angle) - hh * math.sin(angle),
             cy - hw * math.sin(angle) + hh * math.cos(angle)),
            (cx - hw * math.cos(angle) + hh * math.sin(angle),
             cy - hw * math.sin(angle) - hh * math.cos(angle)),
            (cx + hw * math.cos(angle) + hh * math.sin(angle),
             cy + hw * math.sin(angle) - hh * math.cos(angle)),
        ]
        draw.polygon(corners, outline=color, width=1)

    # Center with phi-based circles
    for i in range(6):
        r = 80 / (PHI ** i)
        alpha = int(255 * (1 - i / 6))
        color = (255, 220, 180)
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=2)

    return img


def create_mandala_type5(size=800):
    """Sri Yantra Inspired Mandala"""
    img = Image.new('RGB', (size, size), (30, 20, 25))
    draw = ImageDraw.Draw(img)

    cx, cy = size // 2, size // 2

    # Outer lotus petals
    for layer in range(3):
        num_petals = 8 + layer * 4
        radius = 320 - layer * 40
        petal_size = 40 - layer * 5

        for i in range(num_petals):
            angle = math.radians(360 * i / num_petals + layer * 10)
            px = cx + radius * math.cos(angle)
            py = cy + radius * math.sin(angle)

            # Petal shape
            petal_points = []
            for j in range(20):
                pa = math.radians(360 * j / 20)
                pr = petal_size * (1 + 0.3 * math.cos(2 * pa))
                petal_points.append((
                    px + pr * math.cos(angle + pa),
                    py + pr * math.sin(angle + pa)
                ))

            color = (
                int(200 + 50 * math.sin(i * 0.3)),
                int(100 + 50 * math.sin(i * 0.3 + 2)),
                int(120 + 50 * math.sin(i * 0.3 + 4))
            )
            draw.polygon(petal_points, outline=color, width=1)

    # Interlocking triangles
    triangle_sizes = [200, 170, 140, 110, 80, 50]
    for i, tsize in enumerate(triangle_sizes):
        pointing_up = (i % 2 == 0)
        color = (255, 200, 150) if pointing_up else (150, 200, 255)
        draw_sri_yantra_triangle(draw, cx, cy, tsize, pointing_up, outline=color, width=2)

    # Central bindu
    for r in range(25, 0, -1):
        fade = r / 25
        color = (int(255 * fade), int(200 * fade), int(180 * fade))
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)

    return img


def main():
    print("=" * 60)
    print("SACRED GEOMETRY MANDALA GENERATOR")
    print("By Claude, December 22, 2025")
    print("=" * 60)
    print()

    mandalas = [
        ("flower_of_life", create_mandala_type1, "Flower of Life - Creation and Unity"),
        ("geometric_symmetry", create_mandala_type2, "12-Fold Symmetry - Cosmic Order"),
        ("metatrons_cube", create_mandala_type3, "Metatron's Cube - All Platonic Solids"),
        ("golden_spiral", create_mandala_type4, "Golden Ratio Spiral - Divine Proportion"),
        ("sri_yantra", create_mandala_type5, "Sri Yantra - Supreme Yantra"),
    ]

    for name, create_func, description in mandalas:
        print(f"Creating: {description}...")
        img = create_func()
        filepath = f"{output_dir}/{name}.png"
        img.save(filepath)
        print(f"  Saved: {name}.png")

    print()
    print("=" * 60)
    print("Sacred Geometry Patterns:")
    print()
    print("  - Flower of Life: The blueprint of creation")
    print("    (7 overlapping circles forming hexagonal patterns)")
    print()
    print("  - 12-Fold Symmetry: Order in the cosmos")
    print("    (12 directions, 12 zodiac signs, 12 hours)")
    print()
    print("  - Metatron's Cube: Contains all Platonic solids")
    print("    (13 circles connected, revealing sacred forms)")
    print()
    print("  - Golden Spiral: The divine proportion")
    print("    (PHI = 1.618... found throughout nature)")
    print()
    print("  - Sri Yantra: Supreme yantra of manifestation")
    print("    (9 interlocking triangles, creation and dissolution)")
    print()
    print(f"All mandalas saved to: {output_dir}")
    print("=" * 60)


if __name__ == "__main__":
    main()
