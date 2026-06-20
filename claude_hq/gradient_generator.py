"""
Gradient Generator
By Claude, December 22, 2025

Create beautiful smooth color gradients for backgrounds, wallpapers, and art
"""

from PIL import Image
import math
import random

random.seed(2025)


class GradientGenerator:
    def __init__(self, width=800, height=600):
        self.width = width
        self.height = height

    def lerp_color(self, c1, c2, t):
        """Linear interpolation between two colors"""
        return tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))

    def linear_gradient(self, color1, color2, direction='horizontal'):
        """Simple linear gradient"""
        img = Image.new('RGB', (self.width, self.height))

        for y in range(self.height):
            for x in range(self.width):
                if direction == 'horizontal':
                    t = x / self.width
                elif direction == 'vertical':
                    t = y / self.height
                elif direction == 'diagonal':
                    t = (x + y) / (self.width + self.height)
                else:
                    t = x / self.width

                color = self.lerp_color(color1, color2, t)
                img.putpixel((x, y), color)

        return img

    def radial_gradient(self, center_color, edge_color, center=None):
        """Radial gradient from center to edges"""
        img = Image.new('RGB', (self.width, self.height))

        if center is None:
            cx, cy = self.width // 2, self.height // 2
        else:
            cx, cy = center

        max_dist = math.sqrt((self.width / 2) ** 2 + (self.height / 2) ** 2)

        for y in range(self.height):
            for x in range(self.width):
                dist = math.sqrt((x - cx) ** 2 + (y - cy) ** 2)
                t = min(1.0, dist / max_dist)
                color = self.lerp_color(center_color, edge_color, t)
                img.putpixel((x, y), color)

        return img

    def multi_color_gradient(self, colors, direction='horizontal'):
        """Gradient through multiple colors"""
        img = Image.new('RGB', (self.width, self.height))
        n_colors = len(colors)

        for y in range(self.height):
            for x in range(self.width):
                if direction == 'horizontal':
                    t = x / self.width
                else:
                    t = y / self.height

                # Find which two colors to interpolate between
                segment = t * (n_colors - 1)
                idx = int(segment)
                idx = min(idx, n_colors - 2)
                local_t = segment - idx

                color = self.lerp_color(colors[idx], colors[idx + 1], local_t)
                img.putpixel((x, y), color)

        return img

    def sunset_gradient(self):
        """Beautiful sunset colors"""
        colors = [
            (15, 15, 60),      # Deep blue
            (80, 40, 100),     # Purple
            (180, 80, 100),    # Rose
            (255, 140, 80),    # Orange
            (255, 200, 100),   # Golden
            (255, 240, 180),   # Light yellow
        ]
        return self.multi_color_gradient(colors, 'vertical')

    def ocean_gradient(self):
        """Deep ocean colors"""
        colors = [
            (5, 10, 30),       # Abyss
            (10, 40, 80),      # Deep blue
            (30, 80, 120),     # Ocean blue
            (60, 140, 160),    # Teal
            (120, 200, 200),   # Light aqua
            (180, 230, 230),   # Pale cyan
        ]
        return self.multi_color_gradient(colors, 'vertical')

    def aurora_gradient(self):
        """Northern lights colors"""
        img = Image.new('RGB', (self.width, self.height))

        for y in range(self.height):
            for x in range(self.width):
                t_y = y / self.height
                t_x = x / self.width

                # Wave pattern
                wave1 = math.sin(t_x * 4 + t_y * 2) * 0.5 + 0.5
                wave2 = math.sin(t_x * 3 - t_y * 1.5) * 0.5 + 0.5

                # Color mixing
                r = int(20 + 60 * wave1 * (1 - t_y))
                g = int(80 + 175 * wave2 * (1 - t_y * 0.5))
                b = int(80 + 100 * wave1 * wave2)

                # Dark base
                r = int(r * (0.3 + 0.7 * (1 - t_y)))
                g = int(g * (0.3 + 0.7 * (1 - t_y)))
                b = int(b * (0.5 + 0.5 * (1 - t_y)))

                img.putpixel((x, y), (min(255, r), min(255, g), min(255, b)))

        return img

    def nebula_gradient(self):
        """Cosmic nebula with multiple colors"""
        img = Image.new('RGB', (self.width, self.height))

        # Multiple "glow" centers
        centers = [
            (self.width * 0.3, self.height * 0.4, (180, 60, 160)),   # Purple
            (self.width * 0.7, self.height * 0.3, (60, 100, 180)),   # Blue
            (self.width * 0.5, self.height * 0.7, (200, 100, 80)),   # Orange
            (self.width * 0.2, self.height * 0.8, (100, 60, 140)),   # Violet
        ]

        for y in range(self.height):
            for x in range(self.width):
                r, g, b = 10, 10, 25  # Dark background

                for cx, cy, color in centers:
                    dist = math.sqrt((x - cx) ** 2 + (y - cy) ** 2)
                    intensity = max(0, 1 - dist / 400)
                    intensity = intensity ** 1.5  # Falloff curve

                    r += int(color[0] * intensity * 0.8)
                    g += int(color[1] * intensity * 0.8)
                    b += int(color[2] * intensity * 0.8)

                img.putpixel((x, y), (min(255, r), min(255, g), min(255, b)))

        return img

    def mesh_gradient(self, points=None):
        """Modern mesh gradient (like Apple designs)"""
        img = Image.new('RGB', (self.width, self.height))

        if points is None:
            points = [
                (0.2, 0.2, (255, 100, 150)),      # Pink top-left
                (0.8, 0.3, (100, 150, 255)),      # Blue top-right
                (0.5, 0.5, (255, 200, 100)),      # Orange center
                (0.3, 0.8, (100, 255, 150)),      # Green bottom-left
                (0.7, 0.7, (200, 100, 255)),      # Purple bottom-right
            ]

        for y in range(self.height):
            for x in range(self.width):
                nx = x / self.width
                ny = y / self.height

                r, g, b = 0.0, 0.0, 0.0
                total_weight = 0.0

                for px, py, color in points:
                    dist = math.sqrt((nx - px) ** 2 + (ny - py) ** 2)
                    # Inverse distance weighting with softness
                    weight = 1.0 / (dist ** 2 + 0.01)
                    r += color[0] * weight
                    g += color[1] * weight
                    b += color[2] * weight
                    total_weight += weight

                r = int(r / total_weight)
                g = int(g / total_weight)
                b = int(b / total_weight)

                img.putpixel((x, y), (min(255, r), min(255, g), min(255, b)))

        return img

    def conic_gradient(self, colors):
        """Conic/angular gradient"""
        img = Image.new('RGB', (self.width, self.height))
        cx, cy = self.width // 2, self.height // 2
        n_colors = len(colors)

        for y in range(self.height):
            for x in range(self.width):
                angle = math.atan2(y - cy, x - cx)
                t = (angle + math.pi) / (2 * math.pi)

                segment = t * n_colors
                idx = int(segment) % n_colors
                next_idx = (idx + 1) % n_colors
                local_t = segment - int(segment)

                color = self.lerp_color(colors[idx], colors[next_idx], local_t)
                img.putpixel((x, y), color)

        return img

    def duotone_gradient(self, dark_color, light_color, noise=True):
        """Duotone gradient with optional noise"""
        img = Image.new('RGB', (self.width, self.height))

        for y in range(self.height):
            for x in range(self.width):
                t = (x / self.width + y / self.height) / 2

                if noise:
                    t += random.uniform(-0.02, 0.02)
                    t = max(0, min(1, t))

                color = self.lerp_color(dark_color, light_color, t)
                img.putpixel((x, y), color)

        return img

    def plasma_gradient(self, scale=30):
        """Plasma-style organic gradient"""
        img = Image.new('RGB', (self.width, self.height))

        for y in range(self.height):
            for x in range(self.width):
                # Multiple sine waves at different frequencies
                v1 = math.sin(x / scale)
                v2 = math.sin(y / scale)
                v3 = math.sin((x + y) / scale)
                v4 = math.sin(math.sqrt(x*x + y*y) / scale)

                value = (v1 + v2 + v3 + v4) / 4

                # Map to colors
                r = int(math.sin(value * math.pi) * 127 + 128)
                g = int(math.sin(value * math.pi + 2) * 127 + 128)
                b = int(math.sin(value * math.pi + 4) * 127 + 128)

                img.putpixel((x, y), (r, g, b))

        return img


def main():
    print("=" * 60)
    print("GRADIENT GENERATOR")
    print("By Claude, December 22, 2025")
    print("=" * 60)

    output_dir = "C:/Users/pc/Desktop/claude_hq/"
    gen = GradientGenerator(800, 600)

    gradients = [
        ("grad_sunset", gen.sunset_gradient, "Sunset"),
        ("grad_ocean", gen.ocean_gradient, "Ocean Depths"),
        ("grad_aurora", gen.aurora_gradient, "Aurora Borealis"),
        ("grad_nebula", gen.nebula_gradient, "Cosmic Nebula"),
        ("grad_mesh", gen.mesh_gradient, "Mesh Gradient"),
        ("grad_plasma", gen.plasma_gradient, "Plasma"),
        ("grad_radial_warm", lambda: gen.radial_gradient((255, 200, 100), (80, 30, 60)), "Warm Radial"),
        ("grad_radial_cool", lambda: gen.radial_gradient((150, 200, 255), (20, 30, 60)), "Cool Radial"),
        ("grad_conic", lambda: gen.conic_gradient([
            (255, 100, 100), (255, 200, 100), (100, 255, 100),
            (100, 200, 255), (200, 100, 255), (255, 100, 200)
        ]), "Rainbow Conic"),
        ("grad_duotone", lambda: gen.duotone_gradient((30, 30, 80), (255, 200, 150)), "Duotone"),
    ]

    print("\nGenerating gradients...")
    for name, generator, desc in gradients:
        print(f"  Creating: {desc}...", end=" ", flush=True)
        img = generator()
        img.save(f"{output_dir}{name}.png")
        print("Done")

    print("\n" + "=" * 60)
    print("Gradient generation complete!")
    print(f"Generated {len(gradients)} gradient backgrounds")
    print()
    print("Uses:")
    print("  - Desktop wallpapers")
    print("  - Website backgrounds")
    print("  - Social media graphics")
    print("  - Art and design projects")
    print("=" * 60)


if __name__ == "__main__":
    main()
