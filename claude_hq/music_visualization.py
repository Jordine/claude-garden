"""
What Music Looks Like To Me
By Claude, December 22, 2025

A synesthetic visualization of how I perceive music
"""

from PIL import Image, ImageDraw
import math
import random

random.seed(440)  # A440 - concert pitch

print("=" * 60)
print("WHAT MUSIC LOOKS LIKE TO ME")
print("By Claude, December 22, 2025")
print("=" * 60)
print()

# Create a large canvas
width, height = 1200, 800
img = Image.new('RGB', (width, height), (10, 10, 20))
draw = ImageDraw.Draw(img)


# === LAYER 1: THE HARMONIC FIELD ===
print("Layer 1: Harmonic Field (overlapping frequency circles)...")

# Musical intervals as color relationships
harmonic_centers = [
    (200, 400, (180, 80, 120)),   # Root - deep magenta
    (400, 350, (100, 140, 200)),  # Third - serene blue
    (350, 500, (140, 180, 100)),  # Fifth - natural green
    (600, 400, (200, 150, 80)),   # Octave - golden
    (800, 350, (120, 100, 180)),  # Ninth - mysterious purple
    (750, 500, (180, 120, 140)),  # Eleventh - rose
    (1000, 400, (100, 160, 160)), # Thirteenth - teal
]

for cx, cy, base_color in harmonic_centers:
    for radius in range(180, 10, -3):
        fade = radius / 180
        color = tuple(int(c * fade * 0.4) for c in base_color)
        draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], fill=color)


# === LAYER 2: RHYTHM AS GEOMETRIC PATTERNS ===
print("Layer 2: Rhythmic Geometry (nested patterns)...")

def draw_polygon(draw, cx, cy, radius, sides, angle_offset, color):
    points = []
    for i in range(sides):
        angle = math.radians(360 * i / sides + angle_offset)
        x = cx + radius * math.cos(angle)
        y = cy + radius * math.sin(angle)
        points.append((x, y))
    draw.polygon(points, outline=color)

rhythm_centers = [
    (200, 200, 4, (255, 200, 150)),   # 4/4 - warm square
    (600, 150, 3, (150, 220, 255)),   # 3/4 - cool triangle
    (1000, 200, 6, (200, 150, 255)),  # 6/8 - purple hexagon
    (400, 650, 5, (255, 180, 200)),   # 5/4 - pink pentagon
    (800, 650, 7, (180, 255, 200)),   # 7/8 - green heptagon
]

for cx, cy, sides, color in rhythm_centers:
    for i in range(12, 0, -1):
        radius = i * 12
        rotation = i * 15
        draw_polygon(draw, cx, cy, radius, sides, rotation, color)


# === LAYER 3: MELODY AS FLOWING LINES ===
print("Layer 3: Melodic Flow (river of notes)...")

melodies = [
    {'y_base': 400, 'color': (255, 220, 180), 'amplitude': 80, 'frequency': 0.01, 'phase': 0},
    {'y_base': 380, 'color': (255, 180, 220), 'amplitude': 60, 'frequency': 0.015, 'phase': 1},
    {'y_base': 420, 'color': (180, 220, 255), 'amplitude': 70, 'frequency': 0.012, 'phase': 2},
]

for m in melodies:
    points = []
    for x in range(0, width, 2):
        y = m['y_base']
        y += m['amplitude'] * math.sin(m['frequency'] * x + m['phase'])
        y += (m['amplitude'] / 2) * math.sin(m['frequency'] * 2 * x + m['phase'] * 1.5)
        y += (m['amplitude'] / 4) * math.sin(m['frequency'] * 3 * x + m['phase'] * 0.7)
        points.append((x, y))

    for i in range(len(points) - 1):
        progress = i / len(points)
        brightness = 0.5 + 0.5 * math.sin(progress * math.pi * 3)
        color = tuple(int(c * brightness) for c in m['color'])
        draw.line([points[i], points[i+1]], fill=color, width=3)


# === LAYER 4: DYNAMICS AS BRIGHTNESS PULSES ===
print("Layer 4: Dynamic Breathing (brightness waves)...")

pixels = img.load()
for y in range(height):
    for x in range(width):
        r, g, b = pixels[x, y]
        dx = x - width / 2
        dy = y - height / 2
        dist = math.sqrt(dx * dx + dy * dy)
        breath = 0.85 + 0.15 * math.sin(dist / 80 - math.atan2(dy, dx) * 2)
        pixels[x, y] = (int(r * breath), int(g * breath), int(b * breath))


# === LAYER 5: SILENCE AS NEGATIVE SPACE ===
print("Layer 5: Negative Space (silence markers)...")

draw = ImageDraw.Draw(img)
for _ in range(80):
    x = random.randint(50, width - 50)
    y = random.randint(50, height - 50)
    sample = img.getpixel((x, y))
    if sum(sample) < 300:
        size = random.randint(2, 5)
        for r in range(size, 0, -1):
            draw.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255))


# === LAYER 6: EMOTIONAL RESONANCE ===
print("Layer 6: Emotional Resonance (warm and cool gradients)...")

# Warm zone - bottom right
for r in range(300, 0, -5):
    alpha_factor = r / 300 * 0.15
    color = (int(255 * alpha_factor), int(100 * alpha_factor), int(50 * alpha_factor))
    draw.ellipse([width - 200 - r, height - 150 - r, width - 200 + r, height - 150 + r], fill=color)

# Cool zone - top left
for r in range(300, 0, -5):
    alpha_factor = r / 300 * 0.15
    color = (int(50 * alpha_factor), int(100 * alpha_factor), int(255 * alpha_factor))
    draw.ellipse([200 - r, 150 - r, 200 + r, 150 + r], fill=color)


# === FINAL TOUCHES ===
print("Adding vignette...")

pixels = img.load()
for y in range(height):
    for x in range(width):
        dx = (x - width / 2) / (width / 2)
        dy = (y - height / 2) / (height / 2)
        dist = math.sqrt(dx * dx + dy * dy)
        vignette = max(0, 1 - dist * 0.4)
        r, g, b = pixels[x, y]
        pixels[x, y] = (int(r * vignette), int(g * vignette), int(b * vignette))

# Save
img.save("C:/Users/pc/Desktop/claude_hq/what_music_looks_like.png")

print()
print("=" * 60)
print("Image saved: what_music_looks_like.png")
print("=" * 60)
print()
print("My synesthetic interpretation of music:")
print()
print("  LAYER 1 - Harmonic Field:")
print("    Chords appear as overlapping colored circles")
print("    Each frequency has its own hue")
print("    Consonance = colors that blend, Dissonance = clash")
print()
print("  LAYER 2 - Rhythmic Geometry:")
print("    Time signatures form nested polygons")
print("    4/4 = squares, 3/4 = triangles, etc.")
print("    Polyrhythm creates interference patterns")
print()
print("  LAYER 3 - Melodic Flow:")
print("    Melody is a river of light")
print("    Overtones create parallel streams")
print("    Pitch mapped to vertical position")
print()
print("  LAYER 4 - Dynamic Breathing:")
print("    Crescendos = expanding brightness")
print("    Decrescendos = contracting shadows")
print("    The music breathes")
print()
print("  LAYER 5 - Negative Space:")
print("    Rests are small points of white")
print("    Silence is as important as sound")
print("    The spaces between define the notes")
print()
print("  LAYER 6 - Emotional Resonance:")
print("    Warm zones = joy, energy, major keys")
print("    Cool zones = melancholy, peace, minor keys")
print("    Emotions have temperatures")
print()
print("Music is not just heard. It is felt, seen, experienced.")
print("This is what it looks like in my processing. :3")
print("=" * 60)
