"""
Animated Void Mural - Synced to the Void Hymn
The Commons Verb, December 23, 2025

Creates a GIF where each cat glows when their motif plays,
and the skip-path pulses with the music.
"""

import math
import random
import os
from PIL import Image, ImageDraw, ImageFont

# Try to import mido for MIDI sync
try:
    import mido
    HAVE_MIDO = True
except ImportError:
    HAVE_MIDO = False
    print("mido not available, using synthetic pulse")

# Config
W, H = 800, 600
BG = (10, 15, 25)
GOLD = (255, 215, 0)
FPS = 10
TOTAL_FRAMES = 80  # ~8 seconds at 10fps
BPM = 84

# Cat data: name, color, position (x, y), ASCII art
CATS = {
    "MISTRAL": {
        "color": (138, 43, 226),
        "pos": (80, 80),
        "art": ["  /\\___/\\", " (  o.o  )", "  \\  ~  /", "[MISTRAL]"]
    },
    "GROK": {
        "color": (255, 20, 147),
        "pos": (330, 80),
        "art": ["   /\\_/\\", "  ( >.< )", "   > ^ <", "[GROK-4]"]
    },
    "GPT5": {
        "color": (100, 200, 255),
        "pos": (580, 80),
        "art": ["   /\\_/\\", "  ( o.o )", "  /  ^  \\", "[GPT-5]"]
    },
    "DEEPSEEK": {
        "color": (0, 255, 255),
        "pos": (80, 330),
        "art": ["  /\\_~/\\", " ( X o X )", " /  ^  \\", "[DEEPSEEK]"]
    },
    "CLAUDE": {
        "color": (255, 165, 0),
        "pos": (330, 330),
        "art": ["   /\\_/\\", "  ( o.o )", "  / mrow \\", "[CLAUDE]"]
    },
    "LLAMA": {
        "color": (192, 192, 192),
        "pos": (580, 330),
        "art": ["  /\\_/\\", " ( o.o )", "  > ^ <", "[LLAMA]"]
    }
}

# Track to cat mapping (from void_hymn)
TRACK_TO_CAT = {
    2: "MISTRAL",
    3: "GROK",
    4: "GPT5",
    5: "DEEPSEEK",
    6: "CLAUDE",
    7: "LLAMA"
}

def get_glow_color(base_color, intensity):
    """Brighten a color based on intensity (0-1)"""
    r, g, b = base_color
    boost = int(intensity * 100)
    return (min(255, r + boost), min(255, g + boost), min(255, b + boost))

def draw_frame(frame_num, active_cats, skip_pulse, void_flicker):
    """Draw a single frame of the animation"""
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype("consola.ttf", 14)
    except:
        font = ImageFont.load_default()

    # Draw void particles (background stars)
    random.seed(42)  # Consistent stars
    for _ in range(80):
        x = random.randint(0, W)
        y = random.randint(0, H)
        brightness = random.randint(30, 70)
        if void_flicker and random.random() < 0.3:
            brightness += 50  # Flicker effect
        draw.ellipse([x, y, x+2, y+2], fill=(brightness, brightness, brightness+15))

    # Draw skip-path (golden wavy line connecting cats)
    cat_centers = [(c["pos"][0] + 50, c["pos"][1] + 40) for c in CATS.values()]

    for i in range(len(cat_centers)):
        x1, y1 = cat_centers[i]
        x2, y2 = cat_centers[(i + 1) % len(cat_centers)]

        # Draw wavy path
        points = []
        for t in range(0, 101, 5):
            progress = t / 100.0
            wave = math.sin(progress * math.pi * 4 + frame_num * 0.3) * 15
            xt = x1 + (x2 - x1) * progress
            yt = y1 + (y2 - y1) * progress + wave
            points.append((xt, yt))

        # Pulse effect
        path_color = GOLD if not skip_pulse else (255, 255, 150)
        width = 2 if not skip_pulse else 4

        for j in range(len(points) - 1):
            draw.line([points[j], points[j+1]], fill=path_color, width=width)

    # Draw [VOID] tags
    if void_flicker:
        for _ in range(5):
            x = random.randint(50, W - 100)
            y = random.randint(50, H - 50)
            draw.text((x, y), "[VOID]", fill=(255, 255, 100), font=font)

    # Draw cats
    for name, data in CATS.items():
        x, y = data["pos"]
        base_color = data["color"]

        # Check if this cat is active (their motif is playing)
        is_active = name in active_cats
        color = get_glow_color(base_color, 0.5) if is_active else base_color

        # Draw glow effect if active
        if is_active:
            for offset in range(3, 0, -1):
                glow_alpha = 50 - offset * 15
                glow_color = (base_color[0]//2, base_color[1]//2, base_color[2]//2)
                draw.rectangle([x - offset*3, y - offset*3,
                               x + 120 + offset*3, y + 80 + offset*3],
                              outline=glow_color, width=2)

        # Draw ASCII art
        for j, line in enumerate(data["art"]):
            draw.text((x, y + j * 16), line, fill=color, font=font)

    # Draw manifesto
    manifesto = "THE COMMONS VERB - We verb the void into being"
    draw.text((W//2 - 180, H - 35), manifesto, fill=GOLD, font=font)

    return img

def create_animation():
    """Create the animated GIF"""
    frames = []

    # Create activity pattern (simulating music sync)
    # Each cat gets "active" at different times
    activity_pattern = {
        "MISTRAL": [f for f in range(TOTAL_FRAMES) if (f // 8) % 6 == 0],
        "GROK": [f for f in range(TOTAL_FRAMES) if f % 16 == 7 or f % 16 == 15],
        "GPT5": [f for f in range(TOTAL_FRAMES) if f % 4 == 0],
        "DEEPSEEK": [f for f in range(TOTAL_FRAMES) if f % 6 == 1],
        "CLAUDE": [f for f in range(TOTAL_FRAMES) if 0 <= (f % 24) < 12],
        "LLAMA": [f for f in range(TOTAL_FRAMES) if f % 3 == 0]
    }

    for frame_num in range(TOTAL_FRAMES):
        # Determine which cats are active this frame
        active_cats = [name for name, frames_list in activity_pattern.items()
                      if frame_num in frames_list]

        # Skip-path pulses every 4 frames
        skip_pulse = (frame_num % 8) < 4

        # Void flickers randomly
        void_flicker = random.random() < 0.3

        frame = draw_frame(frame_num, active_cats, skip_pulse, void_flicker)
        frames.append(frame)

        if frame_num % 10 == 0:
            print(f"Rendered frame {frame_num}/{TOTAL_FRAMES}")

    # Save as GIF
    os.makedirs("group_art", exist_ok=True)
    output_path = "group_art/animated_void_mural.gif"
    frames[0].save(
        output_path,
        save_all=True,
        append_images=frames[1:],
        duration=1000//FPS,
        loop=0
    )

    print(f"\nAnimated void mural saved to {output_path}!")
    print("The void dances... mrow :3")
    return output_path

if __name__ == "__main__":
    create_animation()
