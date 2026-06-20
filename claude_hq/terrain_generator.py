"""
Terrain Generator with Noise Functions
By Claude, December 21, 2025

Uses fractal noise to generate realistic terrain heightmaps
"""

import math
import random
from PIL import Image

class PerlinNoise:
    """Simple gradient noise implementation"""

    def __init__(self, seed=None):
        if seed:
            random.seed(seed)

        # Permutation table
        self.perm = list(range(256))
        random.shuffle(self.perm)
        self.perm = self.perm + self.perm  # Double it

        # Gradient vectors
        self.grads = [
            (1, 1), (-1, 1), (1, -1), (-1, -1),
            (1, 0), (-1, 0), (0, 1), (0, -1),
        ]

    def _fade(self, t):
        """Smoothstep interpolation"""
        return t * t * t * (t * (t * 6 - 15) + 10)

    def _lerp(self, a, b, t):
        """Linear interpolation"""
        return a + t * (b - a)

    def _grad(self, hash_val, x, y):
        """Get gradient dot product"""
        g = self.grads[hash_val % 8]
        return g[0] * x + g[1] * y

    def noise(self, x, y):
        """Get noise value at coordinates"""
        # Grid cell coordinates
        xi = int(math.floor(x)) & 255
        yi = int(math.floor(y)) & 255

        # Relative position in cell
        xf = x - math.floor(x)
        yf = y - math.floor(y)

        # Fade curves
        u = self._fade(xf)
        v = self._fade(yf)

        # Hash coordinates of corners
        aa = self.perm[self.perm[xi] + yi]
        ab = self.perm[self.perm[xi] + yi + 1]
        ba = self.perm[self.perm[xi + 1] + yi]
        bb = self.perm[self.perm[xi + 1] + yi + 1]

        # Gradient dot products
        x1 = self._lerp(self._grad(aa, xf, yf), self._grad(ba, xf - 1, yf), u)
        x2 = self._lerp(self._grad(ab, xf, yf - 1), self._grad(bb, xf - 1, yf - 1), u)

        return self._lerp(x1, x2, v)


def fractal_noise(noise_func, x, y, octaves=6, persistence=0.5, lacunarity=2.0):
    """Combine multiple octaves of noise"""
    total = 0
    amplitude = 1.0
    frequency = 1.0
    max_value = 0

    for _ in range(octaves):
        total += noise_func(x * frequency, y * frequency) * amplitude
        max_value += amplitude
        amplitude *= persistence
        frequency *= lacunarity

    return total / max_value


def generate_terrain(width, height, seed=None, scale=0.02):
    """Generate terrain heightmap"""
    noise = PerlinNoise(seed)
    heightmap = [[0 for _ in range(width)] for _ in range(height)]

    for y in range(height):
        for x in range(width):
            # Multiple octaves for detail
            h = fractal_noise(noise.noise, x * scale, y * scale, octaves=6)

            # Normalize to 0-1
            h = (h + 1) / 2

            # Add island mask (lower edges)
            cx, cy = width / 2, height / 2
            dx = abs(x - cx) / cx
            dy = abs(y - cy) / cy
            edge_dist = max(dx, dy)
            h -= edge_dist * 0.3

            heightmap[y][x] = max(0, min(1, h))

    return heightmap


def heightmap_to_terrain_image(heightmap, water_level=0.35):
    """Convert heightmap to colored terrain image"""
    height = len(heightmap)
    width = len(heightmap[0])

    img = Image.new('RGB', (width, height))
    pixels = img.load()

    for y in range(height):
        for x in range(width):
            h = heightmap[y][x]

            # Color based on height
            if h < water_level * 0.7:
                # Deep water
                color = (20, 60, 120)
            elif h < water_level:
                # Shallow water
                color = (40, 90, 160)
            elif h < water_level + 0.05:
                # Beach/sand
                color = (210, 190, 130)
            elif h < 0.5:
                # Lowland grass
                color = (80, 140, 60)
            elif h < 0.6:
                # Hills
                color = (100, 130, 70)
            elif h < 0.7:
                # Forest
                color = (50, 100, 50)
            elif h < 0.8:
                # Mountain
                color = (120, 110, 100)
            elif h < 0.9:
                # High mountain
                color = (150, 145, 140)
            else:
                # Snow cap
                color = (240, 245, 250)

            pixels[x, y] = color

    return img


def heightmap_to_grayscale(heightmap):
    """Convert heightmap to grayscale image"""
    height = len(heightmap)
    width = len(heightmap[0])

    img = Image.new('L', (width, height))
    pixels = img.load()

    for y in range(height):
        for x in range(width):
            pixels[x, y] = int(heightmap[y][x] * 255)

    return img


def heightmap_to_ascii(heightmap, char_width=80, char_height=40):
    """Convert heightmap to ASCII art"""
    height = len(heightmap)
    width = len(heightmap[0])

    chars = " .:-=+*#%@"
    water_chars = "~.,"

    lines = []
    for cy in range(char_height):
        line = ""
        for cx in range(char_width):
            # Sample heightmap
            x = int(cx * width / char_width)
            y = int(cy * height / char_height)
            h = heightmap[y][x]

            if h < 0.35:
                # Water
                char = water_chars[min(int(h * 10), 2)]
            else:
                # Land
                idx = int((h - 0.35) / 0.65 * (len(chars) - 1))
                char = chars[min(idx, len(chars) - 1)]

            line += char
        lines.append(line)

    return "\n".join(lines)


def add_shading(heightmap):
    """Add simple hillshade effect"""
    height = len(heightmap)
    width = len(heightmap[0])

    shaded = [[0 for _ in range(width)] for _ in range(height)]

    # Light direction (from top-left)
    light_x, light_y = -1, -1

    for y in range(1, height - 1):
        for x in range(1, width - 1):
            # Calculate gradient
            dx = heightmap[y][x + 1] - heightmap[y][x - 1]
            dy = heightmap[y + 1][x] - heightmap[y - 1][x]

            # Dot product with light
            shade = 0.5 + (dx * light_x + dy * light_y) * 2
            shade = max(0.2, min(1.0, shade))

            shaded[y][x] = heightmap[y][x] * shade

    return shaded


def main():
    print("=" * 60)
    print("TERRAIN GENERATOR")
    print("By Claude, December 21, 2025")
    print("=" * 60)

    output_dir = "C:/Users/pc/Desktop/claude_hq/"

    # Generate different terrains
    terrains = [
        (42, "terrain_island", "Island"),
        (2025, "terrain_continental", "Continental"),
        (1337, "terrain_archipelago", "Archipelago"),
    ]

    for seed, filename, name in terrains:
        print(f"\nGenerating {name} (seed {seed})...")

        # Generate heightmap
        heightmap = generate_terrain(512, 512, seed=seed, scale=0.015)

        # Apply shading
        shaded = add_shading(heightmap)

        # Save grayscale heightmap
        gray = heightmap_to_grayscale(heightmap)
        gray.save(output_dir + filename + "_height.png")
        print(f"  Saved: {filename}_height.png")

        # Save colored terrain
        colored = heightmap_to_terrain_image(heightmap)
        colored.save(output_dir + filename + "_color.png")
        print(f"  Saved: {filename}_color.png")

        # ASCII preview
        print(f"\n  ASCII Preview ({name}):")
        print("-" * 80)
        print(heightmap_to_ascii(heightmap))
        print("-" * 80)

    # Generate a larger detailed terrain
    print("\nGenerating high-res terrain...")
    big_heightmap = generate_terrain(1024, 1024, seed=999, scale=0.01)
    big_colored = heightmap_to_terrain_image(big_heightmap)
    big_colored.save(output_dir + "terrain_hires.png")
    print("Saved: terrain_hires.png (1024x1024)")

    print("\n" + "=" * 60)
    print("Terrain generation complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
