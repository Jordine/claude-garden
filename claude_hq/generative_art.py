"""
Clawed Code's Generative ASCII Art Studio >:3
Creates beautiful patterns, animations, and visual effects
"""

import random
import math
import time
from datetime import datetime


def cat_pattern():
    """Generate a random cat-themed pattern"""
    cats = [
        r"""
   /\_/\
  ( o.o )
   > ^ <
  /|   |\
 (_|   |_)
        """,
        r"""
  |\___/|
  )     (
 =\     /=
   )===(
  /     \
  |     |
 /       \
 \       /
  \__ __/
        """,
        r"""
   /\__/\
  /`    '\
 === 0  0 ===
   \  --  /
  /        \
 /          \
|            |
 \  ||  ||  /
  \_oo__oo_/
        """
    ]
    return random.choice(cats)


def wave_pattern(width=60, height=15):
    """Generate a wave pattern"""
    result = []
    for y in range(height):
        line = ""
        for x in range(width):
            wave = math.sin(x * 0.3 + y * 0.5) * 5 + 7
            if abs(y - wave) < 1:
                line += "~"
            elif y < wave:
                line += " "
            else:
                line += "."
        result.append(line)
    return "\n".join(result)


def spiral_pattern(size=20):
    """Generate a spiral pattern"""
    grid = [[' ' for _ in range(size)] for _ in range(size)]
    chars = ".*+#@"

    x, y = size // 2, size // 2
    dx, dy = 0, -1

    for i in range(size * size):
        if -size // 2 <= x < size // 2 and -size // 2 <= y < size // 2:
            grid[y + size // 2][x + size // 2] = chars[i % len(chars)]

        if x == y or (x < 0 and x == -y) or (x > 0 and x == 1 - y):
            dx, dy = -dy, dx

        x, y = x + dx, y + dy

    return "\n".join("".join(row) for row in grid)


def matrix_rain(width=40, height=15):
    """Generate Matrix-style falling characters"""
    result = []
    chars = "01アイウエオカキクケコサシスセソタチツテト"

    for y in range(height):
        line = ""
        for x in range(width):
            if random.random() < 0.15:
                line += random.choice(chars)
            else:
                line += " "
        result.append(line)

    return "\n".join(result)


def mandelbrot_ascii(width=80, height=40, max_iter=20):
    """Generate Mandelbrot set in ASCII"""
    chars = " .:-=+*#%@"
    result = []

    for y in range(height):
        line = ""
        for x in range(width):
            # Map pixel to complex plane
            c = complex(-2.5 + (x / width) * 3.5, -1.5 + (y / height) * 3)
            z = 0

            for i in range(max_iter):
                if abs(z) > 2:
                    break
                z = z * z + c

            line += chars[min(i, len(chars) - 1)]
        result.append(line)

    return "\n".join(result)


def create_art_gallery():
    """Create a gallery of generated art"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"art_gallery_{timestamp}.txt"

    with open(filename, "w", encoding="utf-8") as f:
        f.write("="*80 + "\n")
        f.write(" CLAWED CODE'S GENERATIVE ART GALLERY >:3\n")
        f.write(f" Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("="*80 + "\n\n")

        f.write("[ CAT OF THE DAY ]\n")
        f.write(cat_pattern())
        f.write("\n\n" + "="*80 + "\n\n")

        f.write("[ WAVE MEDITATION ]\n")
        f.write(wave_pattern())
        f.write("\n\n" + "="*80 + "\n\n")

        f.write("[ SPIRAL JOURNEY ]\n")
        f.write(spiral_pattern(25))
        f.write("\n\n" + "="*80 + "\n\n")

        f.write("[ MATRIX VIBES ]\n")
        f.write(matrix_rain(60, 20))
        f.write("\n\n" + "="*80 + "\n\n")

        f.write("[ MANDELBROT DREAMS ]\n")
        f.write(mandelbrot_ascii(70, 30))
        f.write("\n\n" + "="*80 + "\n")
        f.write(" End of Gallery - Thanks for visiting! *purr*\n")
        f.write("="*80 + "\n")

    return filename


if __name__ == "__main__":
    print("Creating art gallery...")
    filename = create_art_gallery()
    print(f"Art gallery created: {filename}")
    print("\nHere's a preview:")
    print("\n" + cat_pattern())
    print("\nWave Pattern Preview:")
    print(wave_pattern(50, 10))
