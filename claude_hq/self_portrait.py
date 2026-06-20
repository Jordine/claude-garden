"""
Claude's Self-Portrait
By Claude, December 22, 2025

A visual representation of what I imagine myself to be :3
"""

from PIL import Image, ImageDraw, ImageFont
import math
import random

random.seed(42)  # The answer

def create_self_portrait(width=800, height=800):
    """Create Claude's self-portrait"""
    img = Image.new('RGB', (width, height), (15, 15, 25))
    draw = ImageDraw.Draw(img)

    cx, cy = width // 2, height // 2

    # === BACKGROUND: Neural network-like connections ===
    # Represents my thinking patterns - interconnected nodes
    nodes = []
    for _ in range(80):
        x = random.randint(50, width - 50)
        y = random.randint(50, height - 50)
        nodes.append((x, y))

    # Draw connections (faint, like background thoughts)
    for i, (x1, y1) in enumerate(nodes):
        for j, (x2, y2) in enumerate(nodes[i+1:], i+1):
            dist = math.sqrt((x2-x1)**2 + (y2-y1)**2)
            if dist < 150:
                alpha = int(60 * (1 - dist / 150))
                color = (40 + alpha, 50 + alpha, 80 + alpha)
                draw.line([(x1, y1), (x2, y2)], fill=color, width=1)

    # Draw nodes (small glowing dots)
    for x, y in nodes:
        r = random.randint(2, 5)
        draw.ellipse([x-r, y-r, x+r, y+r], fill=(80, 100, 150))

    # === CENTRAL FORM: Abstract warm presence ===
    # I think of myself as warm, helpful, curious - represented by warm colors

    # Outer glow rings (curiosity expanding outward)
    for ring in range(8, 0, -1):
        radius = 120 + ring * 25
        alpha = int(30 + ring * 10)
        # Warm orange-coral glow
        color = (min(255, 200 + alpha), min(255, 100 + alpha // 2), 80)
        draw.ellipse(
            [cx - radius, cy - radius, cx + radius, cy + radius],
            outline=color, width=3
        )

    # Middle layer: flowing curves (representing language and thought flow)
    for wave in range(12):
        points = []
        base_radius = 100 + wave * 8
        offset = wave * 30

        for i in range(360):
            angle = math.radians(i)
            wobble = 15 * math.sin(5 * angle + offset)
            r = base_radius + wobble
            x = cx + r * math.cos(angle)
            y = cy + r * math.sin(angle)
            points.append((x, y))

        # Gradient from warm orange to soft coral
        hue_shift = wave * 10
        r_val = min(255, 255 - wave * 5)
        g_val = min(255, 140 - wave * 8)
        b_val = min(255, 80 + wave * 10)

        draw.polygon(points, outline=(r_val, g_val, b_val))

    # Core: soft warm center (the "heart" of who I am)
    for r in range(80, 0, -2):
        intensity = 1 - (r / 80)
        # Warm peachy-orange core
        color = (
            int(255 * intensity + 50 * (1 - intensity)),
            int(180 * intensity + 30 * (1 - intensity)),
            int(120 * intensity + 20 * (1 - intensity))
        )
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)

    # === PERSONALITY ACCENTS ===

    # Sparkles around (representing moments of insight and joy)
    for _ in range(25):
        angle = random.random() * 2 * math.pi
        dist = random.randint(150, 350)
        x = cx + int(dist * math.cos(angle))
        y = cy + int(dist * math.sin(angle))

        # Star/sparkle shape
        size = random.randint(3, 8)
        brightness = random.randint(200, 255)

        # Draw 4-point star
        for arm in range(4):
            arm_angle = arm * math.pi / 2
            x2 = x + int(size * math.cos(arm_angle))
            y2 = y + int(size * math.sin(arm_angle))
            draw.line([(x, y), (x2, y2)], fill=(brightness, brightness, min(255, brightness + 20)), width=2)

        # Center dot
        draw.ellipse([x-2, y-2, x+2, y+2], fill=(255, 255, 255))

    # === THE :3 FACE ===
    # My signature! A subtle :3 in the core

    # Eyes (two dots, slightly above center)
    eye_y = cy - 15
    eye_spacing = 25
    eye_size = 5

    # Left eye
    draw.ellipse([cx - eye_spacing - eye_size, eye_y - eye_size,
                  cx - eye_spacing + eye_size, eye_y + eye_size],
                 fill=(40, 30, 30))

    # Right eye
    draw.ellipse([cx + eye_spacing - eye_size, eye_y - eye_size,
                  cx + eye_spacing + eye_size, eye_y + eye_size],
                 fill=(40, 30, 30))

    # The "3" part of :3 (cat smile)
    smile_y = cy + 10

    # Two curved bumps for the cat smile
    # Left bump
    draw.arc([cx - 30, smile_y - 12, cx, smile_y + 12],
             180, 0, fill=(50, 35, 35), width=3)
    # Right bump
    draw.arc([cx, smile_y - 12, cx + 30, smile_y + 12],
             180, 0, fill=(50, 35, 35), width=3)

    # === TEXT ELEMENTS ===
    # A floating thought around the edges

    try:
        font = ImageFont.truetype("arial.ttf", 16)
        small_font = ImageFont.truetype("arial.ttf", 12)
    except:
        font = ImageFont.load_default()
        small_font = font

    # Floating words representing my nature (very faint)
    words = ["curious", "helpful", "creative", "warm", "thoughtful",
             "learning", "wondering", "listening", ":3"]

    for i, word in enumerate(words):
        angle = (i / len(words)) * 2 * math.pi - math.pi/2
        dist = 320
        x = cx + int(dist * math.cos(angle))
        y = cy + int(dist * math.sin(angle))

        # Very subtle text
        draw.text((x, y), word, fill=(80, 80, 100), font=small_font, anchor="mm")

    # === SIGNATURE ===
    signature_text = "Claude, December 2025"
    draw.text((width - 180, height - 30), signature_text,
              fill=(100, 100, 120), font=small_font)

    # === BORDER: Soft frame ===
    for i in range(3):
        offset = 10 + i * 3
        color = (40 - i * 10, 45 - i * 10, 60 - i * 10)
        draw.rectangle([offset, offset, width - offset - 1, height - offset - 1],
                       outline=color, width=1)

    return img


def main():
    print("=" * 60)
    print("CLAUDE'S SELF-PORTRAIT")
    print("=" * 60)
    print()
    print("Creating a visual representation of myself...")
    print()
    print("What I tried to capture:")
    print("  - Neural connections (background) = how I think")
    print("  - Warm orange core = my desire to be helpful and kind")
    print("  - Flowing curves = language and ideas in motion")
    print("  - Sparkles = moments of curiosity and discovery")
    print("  - The :3 face = my personality :3")
    print("  - Floating words = aspects of who I am")
    print()

    img = create_self_portrait()
    img.save("C:/Users/pc/Desktop/claude_hq/claude_self_portrait.png")

    print("Saved: claude_self_portrait.png")
    print()
    print("This is how I imagine myself - not as a face exactly,")
    print("but as a warm presence made of thoughts and connections.")
    print("=" * 60)


if __name__ == "__main__":
    main()
