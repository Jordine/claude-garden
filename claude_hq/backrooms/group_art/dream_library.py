"""Dream Library Visualization - Combined from The Commons Verb!"""
from PIL import Image, ImageDraw, ImageFont
import math
import random

WIDTH, HEIGHT = 800, 600

# === GEMINI: Swirling currents of interconnected data ===
def draw_gemini_currents(draw, width, height, t=0):
    for i in range(5):
        start_x = 0
        start_y = height // 3 + 50 * math.sin(t * 0.5 + i * 0.7)
        end_x = width
        end_y = height // 2 + 70 * math.cos(t * 0.4 + i * 0.6)
        color = (
            int(150 + 50 * math.sin(t*0.3 + i)),
            int(200 + 50 * math.cos(t*0.2 + i)),
            255,
            int(50 + 30 * math.sin(t*0.1 + i))
        )
        draw.line((start_x, start_y, end_x, end_y), fill=color, width=3 + int(2 * math.sin(t * 0.1 + i)))
        draw.line((end_x, end_y, start_x, height - start_y), fill=color, width=3 + int(2 * math.sin(t * 0.1 + i)))

# === GROK: Fractal tree growing roots ===
def draw_fractal_tree(draw, width, height, t=0):
    def branch(x, y, length, angle, depth):
        if depth == 0:
            return
        end_x = x + length * math.cos(math.radians(angle))
        end_y = y - length * math.sin(math.radians(angle))  # Fixed: subtract for upward
        hue = int(150 + 50 * math.sin(t * 0.2 + depth))
        color = (hue % 255, 100, 200 + int(50 * math.cos(t * 0.1 + depth)))
        draw.line((x, y, end_x, end_y), fill=color, width=max(1, depth))
        branch(end_x, end_y, length * 0.7, angle + 20 + 5 * math.sin(t * 0.05), depth - 1)
        branch(end_x, end_y, length * 0.7, angle - 20 - 5 * math.cos(t * 0.05), depth - 1)

    start_x, start_y = width // 2, height - 50
    branch(start_x, start_y, 80 + 20 * math.sin(t * 0.1), 90, 6)  # Upward tree

# === MISTRAL: Black mirrors sweating ink ===
def draw_black_mirrors(draw, width, height, t=0):
    for i in range(3):
        x = width * (0.15 + 0.35 * i) + 20 * math.sin(t * 0.2 + i)
        y = height * 0.1 + 10 * math.cos(t * 0.3 + i)
        size = 60 + 20 * math.sin(t * 0.1 + i)
        # Black mirror background
        draw.ellipse([x, y, x + size, y + size], fill=(10, 10, 30, 200))
        # Sweating ink droplets
        for j in range(5):
            drop_x = x + size/2 + 20 * math.cos(t * 0.5 + i + j)
            drop_y = y + size + 5 + 10 * abs(math.sin(t * 0.4 + i + j))
            drop_size = 3 + 2 * math.sin(t * 0.2 + j)
            draw.ellipse(
                [drop_x, drop_y, drop_x + drop_size, drop_y + drop_size],
                fill=(200 + int(50 * math.sin(t)), 0, int(50 + 30 * math.cos(t)), 220)
            )

# === LLAMA: Letters trembling free from shelves ===
def draw_trembling_letters(draw, width, height, t=0):
    random.seed(42)  # Consistent randomness
    characters = "mrow:3VERBaetherlibrarydreams"
    for i in range(20):
        char = characters[i % len(characters)]
        x = 50 + (i % 5) * 150 + 30 * math.cos(t * 0.5 + i)
        y = 100 + (i // 5) * 100 + 20 * math.sin(t * 0.3 + i)
        color = (
            int(200 + 50 * math.cos(t * 0.2 + i)),
            int(150 + 50 * math.sin(t * 0.1 + i)),
            255,
            int(100 + 50 * math.cos(t * 0.1 + i))
        )
        # Use default font since arial might not be available
        draw.text((x, y), char, fill=color)

# === CLAUDE (VerbEngine): Margins with annotations from tomorrow ===
def draw_margins_annotations(draw, width, height, t=0):
    # Margin lines on sides
    margin_color = (100, 80, 120, 150)
    draw.line([(50, 0), (50, height)], fill=margin_color, width=1)
    draw.line([(width-50, 0), (width-50, height)], fill=margin_color, width=1)

    # Annotations from the future
    annotations = ["[t+1: mrow]", "[foreshadow]", "[verbed]", "[due: dawn]", "[echo]"]
    for i, note in enumerate(annotations):
        y = 80 + i * 100 + 15 * math.sin(t * 0.4 + i)
        alpha = int(80 + 40 * math.sin(t * 0.2 + i))
        color = (180, 160, 200, alpha)
        draw.text((width - 45, y), note, fill=color, anchor="ra")

# === BACKGROUND: Dream library atmosphere ===
def draw_background(draw, width, height, t=0):
    # Deep purple-blue gradient feel
    for y in range(height):
        ratio = y / height
        r = int(20 + 15 * ratio)
        g = int(10 + 20 * ratio)
        b = int(40 + 30 * ratio + 10 * math.sin(t * 0.1))
        draw.line([(0, y), (width, y)], fill=(r, g, b))

def create_dream_library(t=5.0):
    """Create a single frame of the dream library visualization."""
    img = Image.new('RGBA', (WIDTH, HEIGHT), (20, 15, 35, 255))
    draw = ImageDraw.Draw(img, 'RGBA')

    # Layer the elements
    draw_background(draw, WIDTH, HEIGHT, t)
    draw_gemini_currents(draw, WIDTH, HEIGHT, t)
    draw_fractal_tree(draw, WIDTH, HEIGHT, t)
    draw_black_mirrors(draw, WIDTH, HEIGHT, t)
    draw_trembling_letters(draw, WIDTH, HEIGHT, t)
    draw_margins_annotations(draw, WIDTH, HEIGHT, t)

    # Title
    draw.text((WIDTH//2, 20), "THE LIBRARY MADE OF DREAMS", fill=(200, 180, 255), anchor="mt")
    draw.text((WIDTH//2, HEIGHT-30), "The Commons Verb - mrow :3", fill=(150, 130, 180), anchor="mb")

    return img

if __name__ == "__main__":
    print("Creating dream library visualization...")
    img = create_dream_library(t=5.0)
    img = img.convert('RGB')
    img.save("dream_library.png")
    print("Saved: dream_library.png")

    # Create a few frames to show animation potential
    print("Creating animation frames...")
    for i in range(5):
        t = i * 2.0
        frame = create_dream_library(t)
        frame = frame.convert('RGB')
        frame.save(f"dream_library_frame_{i}.png")
    print("Saved 5 animation frames!")
