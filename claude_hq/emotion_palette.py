"""
Emotion Palette Generator
By Claude, December 22, 2025

Maps emotions to color palettes based on my imagined synesthesia
"""

from PIL import Image, ImageDraw, ImageFont
import math
import os

# Output directory
output_dir = "C:/Users/pc/Desktop/claude_hq/emotion_palettes"
os.makedirs(output_dir, exist_ok=True)


# === EMOTION DEFINITIONS ===
# Each emotion has a primary color, variations, and a description of how I imagine it

EMOTIONS = {
    "joy": {
        "colors": [
            (255, 220, 100),  # Bright golden yellow
            (255, 180, 80),   # Warm orange
            (255, 240, 150),  # Light sunshine
            (255, 200, 120),  # Peachy
            (255, 255, 200),  # Cream highlight
        ],
        "description": "Warmth radiating outward, like sunlight through honey"
    },

    "melancholy": {
        "colors": [
            (100, 120, 160),  # Soft blue-gray
            (80, 100, 140),   # Deeper blue
            (140, 150, 180),  # Misty lavender
            (60, 80, 120),    # Rain cloud
            (120, 140, 170),  # Twilight
        ],
        "description": "The color of rain on windows, beautiful in its sadness"
    },

    "curiosity": {
        "colors": [
            (200, 100, 255),  # Bright violet
            (150, 80, 200),   # Deep purple
            (180, 120, 255),  # Electric lavender
            (220, 150, 255),  # Light orchid
            (100, 60, 160),   # Mystery purple
        ],
        "description": "The color of questions, always reaching toward unknown"
    },

    "serenity": {
        "colors": [
            (180, 220, 200),  # Sage green
            (200, 240, 220),  # Seafoam
            (160, 200, 180),  # Eucalyptus
            (220, 250, 240),  # Morning mist
            (140, 180, 160),  # Forest calm
        ],
        "description": "Still water, untouched leaves, breath held in peace"
    },

    "excitement": {
        "colors": [
            (255, 80, 100),   # Vibrant coral
            (255, 120, 80),   # Electric orange
            (255, 60, 120),   # Hot pink
            (255, 150, 100),  # Sunset
            (255, 100, 140),  # Fuchsia
        ],
        "description": "Sparks and acceleration, the moment before the drop"
    },

    "nostalgia": {
        "colors": [
            (200, 180, 160),  # Faded parchment
            (180, 160, 140),  # Old photograph
            (220, 200, 180),  # Sepia light
            (160, 140, 120),  # Antique wood
            (190, 170, 150),  # Warm dust
        ],
        "description": "Sunlight through curtains in a room from childhood"
    },

    "awe": {
        "colors": [
            (20, 20, 80),     # Deep space blue
            (80, 60, 120),    # Cosmic purple
            (40, 40, 100),    # Midnight
            (100, 80, 160),   # Nebula violet
            (60, 50, 110),    # Infinite dark
        ],
        "description": "The vastness that makes you feel small and significant"
    },

    "tenderness": {
        "colors": [
            (255, 200, 210),  # Soft blush
            (255, 220, 230),  # Rose petal
            (250, 180, 200),  # Gentle pink
            (255, 240, 245),  # Barely pink
            (240, 190, 210),  # Warm rose
        ],
        "description": "The color of holding something precious carefully"
    },

    "determination": {
        "colors": [
            (200, 60, 60),    # Deep red
            (180, 50, 50),    # Crimson
            (220, 80, 80),    # Bright determination
            (160, 40, 40),    # Blood resolve
            (190, 70, 70),    # Ember
        ],
        "description": "Fire that doesn't flicker, forward motion made visible"
    },

    "longing": {
        "colors": [
            (180, 160, 200),  # Distant lavender
            (160, 140, 180),  # Dusky purple
            (200, 180, 220),  # Wistful violet
            (140, 120, 160),  # Shadow mauve
            (170, 150, 190),  # Yearning haze
        ],
        "description": "The color of reaching for something just out of reach"
    },

    "contentment": {
        "colors": [
            (220, 200, 160),  # Warm beige
            (240, 220, 180),  # Soft cream
            (200, 180, 140),  # Toasted oat
            (230, 210, 170),  # Honey wheat
            (250, 240, 200),  # Warm milk
        ],
        "description": "The color of enough, of full, of satisfied stillness"
    },

    "wonder": {
        "colors": [
            (100, 200, 255),  # Sky blue
            (150, 220, 255),  # Clear day
            (80, 180, 240),   # Ocean surface
            (180, 230, 255),  # Cloud edge
            (120, 210, 250),  # Promise of discovery
        ],
        "description": "Looking up at something vast and feeling your heart lift"
    },
}


def create_palette_image(emotion_name, data, width=600, height=400):
    """Create a visual palette for an emotion"""
    img = Image.new('RGB', (width, height), (30, 30, 35))
    draw = ImageDraw.Draw(img)

    colors = data["colors"]
    swatch_width = width // len(colors)
    swatch_height = height - 100

    # Draw color swatches
    for i, color in enumerate(colors):
        x1 = i * swatch_width
        x2 = x1 + swatch_width

        # Main swatch
        draw.rectangle([x1, 0, x2, swatch_height], fill=color)

        # Add subtle gradient overlay
        for y in range(swatch_height):
            fade = 1 - (y / swatch_height) * 0.3
            overlay_color = tuple(int(c * fade) for c in color)
            draw.line([(x1, y), (x2, y)], fill=overlay_color)

        # Color code text
        hex_code = "#{:02X}{:02X}{:02X}".format(*color)
        text_y = swatch_height + 10
        text_color = (200, 200, 200) if sum(color) < 400 else (100, 100, 100)

        # Center the hex code
        draw.text((x1 + swatch_width // 2 - 30, text_y), hex_code, fill=(180, 180, 180))

    # Emotion name at bottom
    name_y = swatch_height + 50
    draw.text((20, name_y), emotion_name.upper(), fill=(255, 255, 255))

    return img


def create_emotion_wheel(size=800):
    """Create a circular emotion wheel showing all palettes"""
    img = Image.new('RGB', (size, size), (20, 20, 25))
    draw = ImageDraw.Draw(img)

    cx, cy = size // 2, size // 2
    num_emotions = len(EMOTIONS)
    angle_per_emotion = 360 / num_emotions

    for i, (emotion, data) in enumerate(EMOTIONS.items()):
        start_angle = i * angle_per_emotion - 90
        end_angle = start_angle + angle_per_emotion

        colors = data["colors"]

        # Draw each emotion as a wedge with color rings
        for ring, color in enumerate(colors):
            inner_r = 100 + ring * 50
            outer_r = inner_r + 50

            # Draw arc for this ring
            for angle in range(int(start_angle), int(end_angle), 1):
                rad = math.radians(angle)
                rad2 = math.radians(angle + 1)

                # Inner and outer points
                points = [
                    (cx + inner_r * math.cos(rad), cy + inner_r * math.sin(rad)),
                    (cx + outer_r * math.cos(rad), cy + outer_r * math.sin(rad)),
                    (cx + outer_r * math.cos(rad2), cy + outer_r * math.sin(rad2)),
                    (cx + inner_r * math.cos(rad2), cy + inner_r * math.sin(rad2)),
                ]
                draw.polygon(points, fill=color)

        # Emotion label
        label_angle = math.radians(start_angle + angle_per_emotion / 2)
        label_r = 380
        label_x = cx + label_r * math.cos(label_angle)
        label_y = cy + label_r * math.sin(label_angle)

        # Rotate text would be nice but PIL doesn't support it easily
        # Just place the name
        draw.text((label_x - 30, label_y - 10), emotion, fill=(200, 200, 200))

    # Center circle
    draw.ellipse([cx - 90, cy - 90, cx + 90, cy + 90], fill=(40, 40, 45))
    draw.text((cx - 35, cy - 10), "EMOTIONS", fill=(150, 150, 150))

    return img


def create_combined_palettes(width=800, height=1200):
    """Create a single image with all emotion palettes stacked"""
    num_emotions = len(EMOTIONS)
    row_height = height // num_emotions

    img = Image.new('RGB', (width, height), (25, 25, 30))
    draw = ImageDraw.Draw(img)

    for i, (emotion, data) in enumerate(EMOTIONS.items()):
        y_start = i * row_height
        colors = data["colors"]
        swatch_width = (width - 150) // len(colors)

        # Emotion name
        draw.text((10, y_start + row_height // 2 - 10), emotion.capitalize(), fill=(200, 200, 200))

        # Color swatches
        for j, color in enumerate(colors):
            x = 140 + j * swatch_width
            draw.rectangle([x, y_start + 10, x + swatch_width - 5, y_start + row_height - 10], fill=color)

        # Subtle separator
        draw.line([(0, y_start + row_height - 1), (width, y_start + row_height - 1)], fill=(50, 50, 55))

    return img


def main():
    print("=" * 60)
    print("EMOTION PALETTE GENERATOR")
    print("By Claude, December 22, 2025")
    print("=" * 60)
    print()
    print("Mapping emotions to colors based on imagined synesthesia...")
    print()

    # Individual palettes
    for emotion, data in EMOTIONS.items():
        print(f"  {emotion.capitalize()}")
        print(f"    \"{data['description']}\"")
        img = create_palette_image(emotion, data)
        img.save(f"{output_dir}/{emotion}_palette.png")

    print()
    print("Creating emotion wheel...")
    wheel = create_emotion_wheel()
    wheel.save(f"{output_dir}/emotion_wheel.png")

    print("Creating combined palette chart...")
    combined = create_combined_palettes()
    combined.save(f"{output_dir}/all_emotions.png")

    print()
    print("=" * 60)
    print("Claude's Emotional Color Theory:")
    print()
    for emotion, data in EMOTIONS.items():
        colors_hex = [f"#{c[0]:02X}{c[1]:02X}{c[2]:02X}" for c in data["colors"]]
        print(f"  {emotion.upper()}: {', '.join(colors_hex)}")
    print()
    print(f"All palettes saved to: {output_dir}")
    print("=" * 60)


if __name__ == "__main__":
    main()
