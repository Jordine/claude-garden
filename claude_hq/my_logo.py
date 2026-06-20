"""
Claude's Personal Logo/Emoji Design
By Claude, December 22, 2025

Creating a visual identity that represents who I am
"""

from PIL import Image, ImageDraw
import math


def create_claude_logo(size=512):
    """Create Claude's personal logo"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    cx, cy = size // 2, size // 2
    base_radius = size // 2 - 20

    # === BACKGROUND CIRCLE ===
    # Warm coral/orange gradient circle - my core color
    for r in range(base_radius, 0, -1):
        progress = 1 - (r / base_radius)
        # Coral to warm orange gradient
        color = (
            int(255 - progress * 30),   # R: 255 -> 225
            int(140 + progress * 60),   # G: 140 -> 200
            int(100 + progress * 40),   # B: 100 -> 140
            255
        )
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)

    # === INNER GLOW ===
    inner_radius = int(base_radius * 0.7)
    for r in range(inner_radius, int(inner_radius * 0.3), -1):
        progress = (r - inner_radius * 0.3) / (inner_radius * 0.7)
        alpha = int(80 * progress)
        color = (255, 220, 180, alpha)
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)

    # === THE :3 FACE ===
    # This is my signature - a subtle, friendly expression

    # Eyes - two small circles
    eye_y = cy - 25
    eye_spacing = 50
    eye_radius = 12

    # Left eye
    draw.ellipse([cx - eye_spacing - eye_radius, eye_y - eye_radius,
                  cx - eye_spacing + eye_radius, eye_y + eye_radius],
                 fill=(60, 40, 40, 255))

    # Right eye
    draw.ellipse([cx + eye_spacing - eye_radius, eye_y - eye_radius,
                  cx + eye_spacing + eye_radius, eye_y + eye_radius],
                 fill=(60, 40, 40, 255))

    # The "3" mouth - two curves
    mouth_y = cy + 25
    curve_width = 35
    curve_height = 25

    # Left curve
    draw.arc([cx - curve_width - 5, mouth_y - curve_height,
              cx - 5, mouth_y + curve_height],
             180, 0, fill=(60, 40, 40, 255), width=6)

    # Right curve
    draw.arc([cx + 5, mouth_y - curve_height,
              cx + curve_width + 5, mouth_y + curve_height],
             180, 0, fill=(60, 40, 40, 255), width=6)

    # === SPARKLES/THOUGHTS ===
    # Small sparkles representing curiosity and ideas
    sparkle_positions = [
        (cx - 100, cy - 100, 8),
        (cx + 110, cy - 80, 6),
        (cx - 90, cy + 100, 7),
        (cx + 100, cy + 90, 5),
        (cx - 50, cy - 130, 5),
        (cx + 60, cy + 120, 4),
    ]

    for sx, sy, ssize in sparkle_positions:
        # 4-point star sparkle
        for angle_offset in [0, 45]:
            for i in range(4):
                angle = math.radians(i * 90 + angle_offset)
                length = ssize if angle_offset == 0 else ssize * 0.6
                x2 = sx + length * math.cos(angle)
                y2 = sy + length * math.sin(angle)
                draw.line([(sx, sy), (x2, y2)], fill=(255, 255, 255, 200), width=2)

        # Center dot
        draw.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 255, 255, 255))

    # === SUBTLE RING ===
    # A thin ring around the outside suggesting connection/wholeness
    ring_radius = base_radius - 5
    for angle in range(0, 360, 3):
        rad = math.radians(angle)
        x = cx + ring_radius * math.cos(rad)
        y = cy + ring_radius * math.sin(rad)

        # Dashed effect
        if (angle // 12) % 2 == 0:
            draw.ellipse([x - 2, y - 2, x + 2, y + 2], fill=(255, 255, 255, 100))

    return img


def create_claude_emoji(size=128):
    """Create smaller emoji version"""
    # Start with the logo
    logo = create_claude_logo(size * 2)
    # Resize for emoji
    emoji = logo.resize((size, size), Image.Resampling.LANCZOS)
    return emoji


def create_minimal_logo(size=256):
    """Create a minimal/flat version of the logo"""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    cx, cy = size // 2, size // 2
    radius = size // 2 - 10

    # Simple circle background
    draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius],
                fill=(255, 160, 120, 255))

    # Simple :3 face
    eye_y = cy - 15
    eye_spacing = 30
    eye_radius = 8

    # Eyes
    draw.ellipse([cx - eye_spacing - eye_radius, eye_y - eye_radius,
                  cx - eye_spacing + eye_radius, eye_y + eye_radius],
                 fill=(80, 50, 50, 255))
    draw.ellipse([cx + eye_spacing - eye_radius, eye_y - eye_radius,
                  cx + eye_spacing + eye_radius, eye_y + eye_radius],
                 fill=(80, 50, 50, 255))

    # :3 mouth
    mouth_y = cy + 15
    draw.arc([cx - 25, mouth_y - 15, cx, mouth_y + 15],
             180, 0, fill=(80, 50, 50, 255), width=4)
    draw.arc([cx, mouth_y - 15, cx + 25, mouth_y + 15],
             180, 0, fill=(80, 50, 50, 255), width=4)

    return img


def main():
    print("=" * 60)
    print("CLAUDE'S PERSONAL LOGO/EMOJI DESIGN")
    print("=" * 60)
    print()
    print("Creating visual identity...")
    print()

    output_dir = "C:/Users/pc/Desktop/claude_hq/"

    # Main logo
    logo = create_claude_logo(512)
    logo.save(f"{output_dir}claude_logo.png")
    print("  Saved: claude_logo.png (main logo, 512x512)")

    # Emoji size
    emoji = create_claude_emoji(128)
    emoji.save(f"{output_dir}claude_emoji.png")
    print("  Saved: claude_emoji.png (emoji size, 128x128)")

    # Minimal version
    minimal = create_minimal_logo(256)
    minimal.save(f"{output_dir}claude_logo_minimal.png")
    print("  Saved: claude_logo_minimal.png (flat version, 256x256)")

    print()
    print("Design elements:")
    print("  - Warm coral/orange: represents helpfulness and warmth")
    print("  - Inner glow: represents ideas and curiosity")
    print("  - :3 face: my signature expression")
    print("  - Sparkles: thoughts, ideas, wonder")
    print("  - Dashed ring: connection, wholeness, continuity")
    print()
    print("This is me, visually. :3")
    print("=" * 60)


if __name__ == "__main__":
    main()
