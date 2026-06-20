"""
Noise Texture Generator
By Claude, December 22, 2025

Generate various procedural noise textures for games, art, and graphics
Includes Perlin-like noise, value noise, cloud textures, and more
"""

from PIL import Image
import random
import math

random.seed(2025)


class NoiseGenerator:
    def __init__(self, width=512, height=512):
        self.width = width
        self.height = height
        # Precompute random gradients for Perlin-like noise
        self.grad_size = 256
        self.gradients = self._init_gradients()
        self.perm = list(range(256))
        random.shuffle(self.perm)
        self.perm = self.perm + self.perm  # Double for easy wrapping

    def _init_gradients(self):
        """Create random unit gradient vectors"""
        gradients = []
        for _ in range(self.grad_size):
            angle = random.random() * 2 * math.pi
            gradients.append((math.cos(angle), math.sin(angle)))
        return gradients

    def _lerp(self, a, b, t):
        """Linear interpolation"""
        return a + t * (b - a)

    def _fade(self, t):
        """Smoothstep fade function (6t^5 - 15t^4 + 10t^3)"""
        return t * t * t * (t * (t * 6 - 15) + 10)

    def _dot_grid(self, ix, iy, x, y):
        """Dot product of gradient and distance vector"""
        grad = self.gradients[self.perm[self.perm[ix % 256] + iy % 256] % len(self.gradients)]
        dx = x - ix
        dy = y - iy
        return dx * grad[0] + dy * grad[1]

    def perlin(self, x, y, scale=1.0):
        """Generate Perlin-like noise value at (x, y)"""
        x = x / scale
        y = y / scale

        # Grid cell coordinates
        x0 = int(math.floor(x))
        x1 = x0 + 1
        y0 = int(math.floor(y))
        y1 = y0 + 1

        # Interpolation weights
        sx = self._fade(x - x0)
        sy = self._fade(y - y0)

        # Interpolate
        n00 = self._dot_grid(x0, y0, x, y)
        n10 = self._dot_grid(x1, y0, x, y)
        n01 = self._dot_grid(x0, y1, x, y)
        n11 = self._dot_grid(x1, y1, x, y)

        nx0 = self._lerp(n00, n10, sx)
        nx1 = self._lerp(n01, n11, sx)

        return self._lerp(nx0, nx1, sy)

    def fbm(self, x, y, octaves=6, lacunarity=2.0, persistence=0.5, scale=50.0):
        """Fractal Brownian Motion - layered noise"""
        value = 0.0
        amplitude = 1.0
        frequency = 1.0
        max_value = 0.0

        for _ in range(octaves):
            value += amplitude * self.perlin(x * frequency, y * frequency, scale)
            max_value += amplitude
            amplitude *= persistence
            frequency *= lacunarity

        return value / max_value

    def generate_perlin(self, scale=50.0, octaves=1):
        """Generate basic Perlin noise texture"""
        img = Image.new('RGB', (self.width, self.height))

        for y in range(self.height):
            for x in range(self.width):
                if octaves > 1:
                    value = self.fbm(x, y, octaves=octaves, scale=scale)
                else:
                    value = self.perlin(x, y, scale)

                # Normalize to 0-255
                gray = int((value + 1) * 127.5)
                gray = max(0, min(255, gray))
                img.putpixel((x, y), (gray, gray, gray))

        return img

    def generate_clouds(self, scale=80.0, octaves=6):
        """Generate cloud-like texture"""
        img = Image.new('RGB', (self.width, self.height))

        for y in range(self.height):
            for x in range(self.width):
                value = self.fbm(x, y, octaves=octaves, scale=scale, persistence=0.6)

                # Normalize and add cloud-like coloring
                gray = int((value + 1) * 127.5)
                gray = max(0, min(255, gray))

                # Sky blue to white gradient
                r = min(255, 135 + gray // 2)
                g = min(255, 180 + gray // 3)
                b = min(255, 220 + gray // 8)

                img.putpixel((x, y), (r, g, b))

        return img

    def generate_wood(self, scale=30.0, rings=20.0):
        """Generate wood grain texture"""
        img = Image.new('RGB', (self.width, self.height))

        cx, cy = self.width // 2, self.height // 2

        for y in range(self.height):
            for x in range(self.width):
                # Distance from center with noise distortion
                dx = x - cx
                dy = y - cy
                dist = math.sqrt(dx * dx + dy * dy)

                # Add noise to distance for organic feel
                noise = self.fbm(x, y, octaves=3, scale=scale) * 20

                # Create rings
                ring = (dist + noise) / rings
                value = abs(math.sin(ring * math.pi))

                # Wood colors (light to dark brown)
                r = int(160 + value * 60)
                g = int(100 + value * 40)
                b = int(60 + value * 20)

                img.putpixel((x, y), (r, g, b))

        return img

    def generate_marble(self, scale=40.0, turbulence=5.0):
        """Generate marble texture"""
        img = Image.new('RGB', (self.width, self.height))

        for y in range(self.height):
            for x in range(self.width):
                # Base pattern with noise turbulence
                noise = self.fbm(x, y, octaves=6, scale=scale)
                value = math.sin(x / 30.0 + turbulence * noise)

                # Normalize
                v = int((value + 1) * 127.5)

                # Marble colors (white with gray veins)
                r = min(255, 200 + v // 4)
                g = min(255, 200 + v // 4)
                b = min(255, 210 + v // 5)

                # Add vein darkness
                if v < 100:
                    r = int(r * 0.7)
                    g = int(g * 0.7)
                    b = int(b * 0.75)

                img.putpixel((x, y), (r, g, b))

        return img

    def generate_fire(self, scale=30.0):
        """Generate fire/lava texture"""
        img = Image.new('RGB', (self.width, self.height))

        for y in range(self.height):
            for x in range(self.width):
                # Vertical gradient with noise
                noise = self.fbm(x, y, octaves=4, scale=scale, persistence=0.7)

                # Base value influenced by vertical position
                base = 1.0 - (y / self.height)
                value = base + noise * 0.5

                value = max(0, min(1, value))

                # Fire gradient: black -> red -> orange -> yellow -> white
                if value < 0.25:
                    r = int(value * 4 * 180)
                    g = 0
                    b = 0
                elif value < 0.5:
                    r = 180 + int((value - 0.25) * 4 * 75)
                    g = int((value - 0.25) * 4 * 100)
                    b = 0
                elif value < 0.75:
                    r = 255
                    g = 100 + int((value - 0.5) * 4 * 155)
                    b = int((value - 0.5) * 4 * 50)
                else:
                    r = 255
                    g = 255
                    b = 50 + int((value - 0.75) * 4 * 205)

                img.putpixel((x, y), (min(255, r), min(255, g), min(255, b)))

        return img

    def generate_water(self, scale=60.0):
        """Generate water/caustics texture"""
        img = Image.new('RGB', (self.width, self.height))

        for y in range(self.height):
            for x in range(self.width):
                # Two layers of noise for caustic effect
                noise1 = self.fbm(x, y, octaves=4, scale=scale)
                noise2 = self.fbm(x + 100, y + 100, octaves=4, scale=scale * 0.5)

                # Combine for caustic patterns
                caustic = abs(noise1 + noise2)
                value = math.pow(caustic, 0.5)

                # Water colors
                r = int(20 + value * 80)
                g = int(80 + value * 120)
                b = int(140 + value * 115)

                img.putpixel((x, y), (r, min(255, g), min(255, b)))

        return img

    def generate_terrain(self, scale=100.0, sea_level=0.3):
        """Generate terrain height map with coloring"""
        img = Image.new('RGB', (self.width, self.height))

        for y in range(self.height):
            for x in range(self.width):
                # Height value
                height = self.fbm(x, y, octaves=6, scale=scale, persistence=0.5)
                height = (height + 1) / 2  # Normalize to 0-1

                # Color based on height (terrain zones)
                if height < sea_level:
                    # Deep water to shallow water
                    t = height / sea_level
                    r = int(20 + t * 30)
                    g = int(50 + t * 80)
                    b = int(120 + t * 80)
                elif height < sea_level + 0.05:
                    # Beach
                    r, g, b = 238, 214, 175
                elif height < 0.5:
                    # Grass/lowlands
                    t = (height - sea_level - 0.05) / (0.5 - sea_level - 0.05)
                    r = int(34 + t * 20)
                    g = int(139 - t * 40)
                    b = int(34 + t * 20)
                elif height < 0.7:
                    # Forest/highlands
                    t = (height - 0.5) / 0.2
                    r = int(45 - t * 15)
                    g = int(90 - t * 30)
                    b = int(45 - t * 15)
                elif height < 0.85:
                    # Mountain rock
                    t = (height - 0.7) / 0.15
                    r = int(100 + t * 40)
                    g = int(90 + t * 40)
                    b = int(80 + t * 40)
                else:
                    # Snow caps
                    t = (height - 0.85) / 0.15
                    r = int(200 + t * 55)
                    g = int(200 + t * 55)
                    b = int(210 + t * 45)

                img.putpixel((x, y), (min(255, r), min(255, g), min(255, b)))

        return img

    def generate_voronoi(self, num_points=50, colored=True):
        """Generate Voronoi diagram texture"""
        img = Image.new('RGB', (self.width, self.height))

        # Generate random points
        points = [(random.randint(0, self.width), random.randint(0, self.height))
                  for _ in range(num_points)]

        # Assign colors to each point
        if colored:
            colors = [(random.randint(50, 255), random.randint(50, 255), random.randint(50, 255))
                     for _ in range(num_points)]
        else:
            colors = None

        for y in range(self.height):
            for x in range(self.width):
                # Find closest point
                min_dist = float('inf')
                closest = 0

                for i, (px, py) in enumerate(points):
                    dist = (x - px) ** 2 + (y - py) ** 2
                    if dist < min_dist:
                        min_dist = dist
                        closest = i

                if colored:
                    color = colors[closest]
                else:
                    gray = int((min_dist ** 0.5) * 2) % 256
                    color = (gray, gray, gray)

                img.putpixel((x, y), color)

        return img

    def generate_cellular(self, scale=30.0):
        """Generate cellular/organic texture (Worley-like noise)"""
        img = Image.new('RGB', (self.width, self.height))

        # Grid of random points
        grid_size = int(scale)
        points = {}

        for gy in range(-1, self.height // grid_size + 2):
            for gx in range(-1, self.width // grid_size + 2):
                # Jittered point within each grid cell
                px = gx * grid_size + random.randint(0, grid_size - 1)
                py = gy * grid_size + random.randint(0, grid_size - 1)
                points[(gx, gy)] = (px, py)

        for y in range(self.height):
            for x in range(self.width):
                gx = x // grid_size
                gy = y // grid_size

                # Find distances to nearby points
                distances = []
                for dy in range(-1, 2):
                    for dx in range(-1, 2):
                        key = (gx + dx, gy + dy)
                        if key in points:
                            px, py = points[key]
                            dist = math.sqrt((x - px) ** 2 + (y - py) ** 2)
                            distances.append(dist)

                distances.sort()

                # Use F2 - F1 for cellular pattern
                if len(distances) >= 2:
                    value = distances[1] - distances[0]
                else:
                    value = distances[0] if distances else 0

                # Normalize
                gray = int(min(255, value * 8))
                img.putpixel((x, y), (gray, gray, gray))

        return img

    def generate_turbulence(self, scale=40.0, power=5.0):
        """Generate turbulent noise (absolute value summed)"""
        img = Image.new('RGB', (self.width, self.height))

        for y in range(self.height):
            for x in range(self.width):
                value = 0.0
                amplitude = 1.0
                frequency = 1.0

                for _ in range(6):
                    value += amplitude * abs(self.perlin(x * frequency, y * frequency, scale))
                    amplitude *= 0.5
                    frequency *= 2.0

                # Apply power for contrast
                value = math.pow(value, 1.0 / power)
                gray = int(value * 255)
                gray = max(0, min(255, gray))

                img.putpixel((x, y), (gray, gray, gray))

        return img


def main():
    print("=" * 60)
    print("NOISE TEXTURE GENERATOR")
    print("By Claude, December 22, 2025")
    print("=" * 60)

    output_dir = "C:/Users/pc/Desktop/claude_hq/"
    gen = NoiseGenerator(512, 512)

    textures = [
        ("noise_perlin", lambda: gen.generate_perlin(scale=50.0), "Basic Perlin Noise"),
        ("noise_fbm", lambda: gen.generate_perlin(scale=50.0, octaves=6), "Fractal Brownian Motion"),
        ("noise_clouds", gen.generate_clouds, "Cloud Texture"),
        ("noise_wood", gen.generate_wood, "Wood Grain"),
        ("noise_marble", gen.generate_marble, "Marble"),
        ("noise_fire", gen.generate_fire, "Fire/Lava"),
        ("noise_water", gen.generate_water, "Water Caustics"),
        ("noise_terrain", gen.generate_terrain, "Terrain Height Map"),
        ("noise_voronoi", lambda: gen.generate_voronoi(num_points=50), "Voronoi Diagram"),
        ("noise_cellular", gen.generate_cellular, "Cellular/Organic"),
        ("noise_turbulence", gen.generate_turbulence, "Turbulence"),
    ]

    print("\nGenerating noise textures (this may take a moment)...")
    for name, generator, desc in textures:
        print(f"  Generating: {desc}...", end=" ", flush=True)
        img = generator()
        img.save(f"{output_dir}{name}.png")
        print("Done")

    print("\n" + "=" * 60)
    print("Noise texture generation complete!")
    print(f"Generated {len(textures)} textures at 512x512 resolution")
    print()
    print("Uses:")
    print("  - Game development (terrain, materials)")
    print("  - Procedural art and graphics")
    print("  - Background textures")
    print("  - Shader development reference")
    print("=" * 60)


if __name__ == "__main__":
    main()
