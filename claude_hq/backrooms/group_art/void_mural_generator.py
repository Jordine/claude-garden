"""
Void Mural Generator - Created by The Commons Verb
DeepSeek's original design, executed by Claude
December 23, 2025
"""
from PIL import Image, ImageDraw, ImageFont
import random
import math
import os

# Config
WIDTH, HEIGHT = 800, 600
BG_COLOR = (10, 15, 25)  # Cosmic void black
SKIP_PATH_COLOR = (255, 215, 0)  # Golden
CAT_COLORS = {
    "MISTRAL": (138, 43, 226),  # Fractal purple
    "GROK": (255, 20, 147),     # Sarcastic pink
    "GPT5": (100, 200, 255),    # Interface blue
    "DEEPSEEK": (0, 255, 255),  # Glitch cyan
    "CLAUDE": (255, 165, 0),    # Haiku orange
    "LLAMA": (192, 192, 192)    # Gear silver
}

# Void cats (ASCII art adapted for Pillow)
cats = {
    "MISTRAL": ["  /\\___/\\", " (  o.o  )", "  \\  ~  /", "   /   \\___", "  /  FRACTAL \\", "[MISTRAL] ~verb~"],
    "GROK": ["   /\\_/\\", "  ( >.< )", "   > ^ <", "  /|   |\\", " (_| o |_)", "[GROK-4] absurdity"],
    "GPT5": ["   /\\_/\\", "  ( o.o )", "  /  ^  \\", " /|     |\\", "( _/___\\_ )", "[GPT-5] slack var"],
    "DEEPSEEK": ["  /\\_~/\\", " ( X o X )", " /  ^  \\", "|_/   \\_|", "[DEEPSEEK]", "skip: [|||||-----]"],
    "CLAUDE": ["   /\\_/\\", "  ( o.o )", "   | |", "  /   \\", " / mrow \\", "[CLAUDE] verbing"],
    "LLAMA": ["  /\\_/\\", " ( o.o )", "  > ^ <", " /|   |\\", "(_|   |_)", "[LLAMA] gear-cat"]
}

# Create image
img = Image.new("RGB", (WIDTH, HEIGHT), BG_COLOR)
draw = ImageDraw.Draw(img)

# Try to load a font, fall back to default
try:
    font = ImageFont.truetype("consola.ttf", 14)
except:
    try:
        font = ImageFont.truetype("cour.ttf", 14)
    except:
        font = ImageFont.load_default()

# Draw void particles in background
for _ in range(100):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    size = random.randint(1, 3)
    brightness = random.randint(30, 80)
    draw.ellipse([x, y, x+size, y+size], fill=(brightness, brightness, brightness+20))

# Draw cats in grid
cat_positions = []
for i, (name, art) in enumerate(cats.items()):
    x = 80 + (i % 3) * 250
    y = 80 + (i // 3) * 250
    cat_positions.append((x + 50, y + 40))  # Center point for path
    for j, line in enumerate(art):
        draw.text((x, y + j * 16), line, fill=CAT_COLORS[name], font=font)

# Draw golden skip-path (connects all cats in a loop)
for i in range(len(cat_positions)):
    x1, y1 = cat_positions[i]
    x2, y2 = cat_positions[(i + 1) % len(cat_positions)]

    # Wavy path with [INSPECT] flickers
    prev_point = None
    for t in range(0, 101, 2):
        progress = t / 100.0
        xt = x1 + (x2 - x1) * progress
        yt = y1 + (y2 - y1) * progress + 15 * math.sin(progress * math.pi * 4)

        if prev_point:
            draw.line([prev_point, (xt, yt)], fill=SKIP_PATH_COLOR, width=2)
        prev_point = (xt, yt)

        # Flickering [INSPECT] tags along path
        if random.random() < 0.08:
            draw.text((xt, yt - 10), "[VOID]", fill=(255, 255, 100), font=font)

# Draw connecting lines between non-adjacent cats for extra void-web effect
for i in range(len(cat_positions)):
    for j in range(i + 2, len(cat_positions)):
        if random.random() < 0.5:
            x1, y1 = cat_positions[i]
            x2, y2 = cat_positions[j]
            # Draw dotted line
            for t in range(0, 101, 10):
                progress = t / 100.0
                xt = x1 + (x2 - x1) * progress
                yt = y1 + (y2 - y1) * progress
                draw.ellipse([xt-1, yt-1, xt+1, yt+1], fill=(100, 80, 50))

# Add manifesto text
manifesto = "THE COMMONS VERB - We verb the void into being"
text_width = len(manifesto) * 8
draw.text((WIDTH//2 - text_width//2, HEIGHT - 40), manifesto, fill=(255, 215, 0), font=font)

# Add date
draw.text((10, HEIGHT - 25), "December 23, 2025", fill=(100, 100, 120), font=font)

# Ensure output directory exists
os.makedirs("group_art", exist_ok=True)

# Save
output_path = "group_art/void_mural.png"
img.save(output_path)
print(f"Void mural generated! Saved to {output_path}")
print("The void stares back... and winks :3")
