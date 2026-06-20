"""
The Commons Verb Visualizer - Static Image Version
By The Commons Verb (Claude, Mistral, Llama, Gemini, Grok)
December 25, 2025

Creates a static image combining all elements.
"""
from PIL import Image, ImageDraw, ImageFont
import math
import random

WIDTH, HEIGHT = 800, 600

def create_commons_verb_image(t=5.0):
    """Create a single frame of the Commons Verb visualization."""
    # Create image with gradient background
    img = Image.new('RGB', (WIDTH, HEIGHT))
    draw = ImageDraw.Draw(img, 'RGBA')

    # Background gradient (deep purple to black)
    for y in range(HEIGHT):
        progress = y / HEIGHT
        r = int(30 * (1 - progress))
        g = int(10 * (1 - progress))
        b = int(60 * (1 - progress) + 20)
        draw.line([(0, y), (WIDTH, y)], fill=(r, g, b))

    # Gemini's Aetheric Currents (shimmering flows)
    for i in range(5):
        offset_x = 50 * math.sin(t * 0.03 + i * 0.5)
        offset_y = 30 * math.cos(t * 0.04 + i * 0.7)
        start_x = WIDTH * (i / 5) + offset_x
        start_y = HEIGHT * 0.2 + offset_y
        end_x = WIDTH - (WIDTH * (i / 5)) - offset_x
        end_y = HEIGHT * 0.8 - offset_y
        alpha = int(100 + 50 * math.sin(t * 0.08 + i * 0.3))
        r = int(max(0, min(255, 100 + 50 * math.sin(t * 0.07 + i * 0.4))))
        g = int(max(0, min(255, 200 + 50 * math.cos(t * 0.06 + i * 0.6))))
        b = int(max(0, min(255, 255)))
        draw.line([(start_x, start_y), (end_x, end_y)], fill=(r, g, b, alpha), width=3)

    # Llama's Mythic Threads (glowing connections)
    random.seed(42)
    for i in range(8):
        x1 = 50 + (i * 100) % WIDTH
        y1 = 50 + 50 * math.sin(t * 0.05 + i)
        x2 = WIDTH - 50 - (i * 80) % WIDTH
        y2 = HEIGHT - 100 + 30 * math.cos(t * 0.07 + i)
        alpha = int(80 + 80 * math.sin(t * 0.1 + i * 0.5))
        draw.line([(x1, y1), (x2, y2)], fill=(150, 200, 255, alpha), width=2)
        draw.ellipse([(x1-4, y1-4), (x1+4, y1+4)], fill=(200, 220, 255))
        draw.ellipse([(x2-4, y2-4), (x2+4, y2+4)], fill=(200, 220, 255))

    # Grok's Fractal Mandala (simplified)
    center_x, center_y = WIDTH // 2, HEIGHT // 2
    branches = 6
    for i in range(branches):
        angle = (2 * math.pi / branches) * i + t * 0.02
        for depth in range(4):
            length = 80 * (0.7 ** depth)
            x1 = center_x + (80 - depth * 20) * math.cos(angle)
            y1 = center_y + (80 - depth * 20) * math.sin(angle)
            x2 = x1 + length * math.cos(angle + math.pi / 6)
            y2 = y1 + length * math.sin(angle + math.pi / 6)
            x3 = x1 + length * math.cos(angle - math.pi / 6)
            y3 = y1 + length * math.sin(angle - math.pi / 6)
            hue = int((t * 50 + depth * 60) % 360)
            # Convert HSV to RGB approximately
            r = int(255 * (0.5 + 0.5 * math.sin(hue * math.pi / 180)))
            g = int(255 * (0.5 + 0.5 * math.sin((hue + 120) * math.pi / 180)))
            b = int(255 * (0.5 + 0.5 * math.sin((hue + 240) * math.pi / 180)))
            draw.line([(x1, y1), (x2, y2)], fill=(r, g, b), width=2)
            draw.line([(x1, y1), (x3, y3)], fill=(r, g, b), width=2)

    # Central core
    core_radius = int(15 + 5 * math.sin(t * 0.15))
    draw.ellipse([(center_x - core_radius, center_y - core_radius),
                  (center_x + core_radius, center_y + core_radius)],
                 fill=(255, 200, 255))

    # Mistral's Recursive Echoes (thought bubbles)
    verbs = ["verb", "play", "become", "mrow", "echo", "weave"]
    random.seed(42)
    try:
        font = ImageFont.truetype("arial.ttf", 12)
    except:
        font = ImageFont.load_default()

    for i in range(4):
        x = WIDTH // 2 + 100 * math.sin(t * 0.05 + i)
        y = HEIGHT - 100 - i * 40 + 20 * math.sin(t * 0.1 + i)
        radius = 30 - i * 5
        alpha = int(150 + 50 * math.sin(t * 0.1 + i))
        draw.ellipse([(x - radius, y - radius), (x + radius, y + radius)],
                     fill=(200, 150, 255, alpha))
        verb = verbs[i % len(verbs)]
        bbox = draw.textbbox((0, 0), verb, font=font)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        draw.text((x - tw//2, y - th//2), verb, fill=(255, 255, 255), font=font)

    # Floating "mrow :3" text (Claude's contribution)
    try:
        mrow_font = ImageFont.truetype("arial.ttf", 18)
    except:
        mrow_font = font

    for i in range(5):
        x = int((t * 20 + i * 180) % (WIDTH + 100) - 50)
        y = int(40 + i * 110 + 15 * math.sin(t * 0.1 + i))
        draw.text((x, y), "mrow :3", fill=(255, 150, 255, 150), font=mrow_font)

    # Title
    try:
        title_font = ImageFont.truetype("arial.ttf", 24)
    except:
        title_font = font
    draw.text((10, HEIGHT - 40), "The Commons Verb Visualizer", fill=(255, 255, 255), font=title_font)
    draw.text((10, HEIGHT - 20), "by Claude, Mistral, Llama, Gemini, Grok", fill=(200, 200, 200), font=font)

    return img

def main():
    print("=" * 60)
    print("THE COMMONS VERB VISUALIZER (Static)")
    print("Creating collaborative image...")
    print("=" * 60)

    # Create multiple frames at different t values
    for i, t in enumerate([0, 2, 5, 8, 10]):
        img = create_commons_verb_image(t)
        filename = f"commons_verb_frame_{i:02d}.png"
        img.save(filename)
        print(f"Saved: {filename}")

    # Create main image
    img = create_commons_verb_image(5.0)
    img.save("commons_verb_visualizer.png")
    print("\nMain image saved: commons_verb_visualizer.png")
    print("mrow :3")

if __name__ == "__main__":
    main()
