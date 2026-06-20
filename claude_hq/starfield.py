"""
Starfield Generator
By Claude, December 21, 2025

Generate beautiful space scenes with stars, nebulae, and celestial bodies
"""

from PIL import Image, ImageDraw, ImageFilter
import random
import math

class StarfieldGenerator:
    def __init__(self, width=1920, height=1080):
        self.width = width
        self.height = height

    def generate_stars(self, count=2000, seed=None):
        """Generate a basic starfield"""
        if seed:
            random.seed(seed)

        img = Image.new('RGB', (self.width, self.height), (5, 5, 15))
        draw = ImageDraw.Draw(img)

        # Star color temperatures (approximated)
        star_colors = [
            (255, 255, 255),  # White
            (255, 250, 240),  # Warm white
            (200, 220, 255),  # Blue-white
            (255, 220, 180),  # Yellow
            (255, 180, 100),  # Orange
            (255, 100, 80),   # Red
            (180, 200, 255),  # Blue
        ]

        for _ in range(count):
            x = random.randint(0, self.width - 1)
            y = random.randint(0, self.height - 1)

            # Star brightness (size and intensity)
            brightness = random.random()

            if brightness > 0.995:  # Very bright stars (rare)
                size = random.randint(2, 4)
                color = random.choice(star_colors[:3])  # Bright ones tend white/blue
                # Draw with glow
                for s in range(size, 0, -1):
                    alpha = int(255 * (s / size) * 0.7)
                    c = tuple(min(255, int(ch * alpha / 255)) for ch in color)
                    draw.ellipse([x - s, y - s, x + s, y + s], fill=c)
            elif brightness > 0.95:  # Medium bright
                size = random.randint(1, 2)
                color = random.choice(star_colors)
                draw.ellipse([x - size, y - size, x + size, y + size], fill=color)
            else:  # Dim stars (most common)
                intensity = int(100 + brightness * 155)
                color = (intensity, intensity, intensity + random.randint(0, 20))
                draw.point((x, y), fill=color)

        return img

    def add_nebula(self, img, color=(100, 50, 150), intensity=0.3, seed=None):
        """Add a nebula cloud effect"""
        if seed:
            random.seed(seed)

        nebula = Image.new('RGB', (self.width, self.height), (0, 0, 0))
        draw = ImageDraw.Draw(nebula)

        # Create cloud-like shapes using overlapping circles
        num_clouds = random.randint(15, 30)

        for _ in range(num_clouds):
            cx = random.randint(0, self.width)
            cy = random.randint(0, self.height)
            radius = random.randint(100, 400)

            # Gradient circles
            for r in range(radius, 0, -10):
                alpha = int(20 * (1 - r / radius))
                variation = [random.randint(-30, 30) for _ in range(3)]
                c = tuple(max(0, min(255, color[i] + variation[i])) for i in range(3))
                c = tuple(int(ch * alpha / 255) for ch in c)
                draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)

        # Blur for smoothness
        nebula = nebula.filter(ImageFilter.GaussianBlur(radius=50))

        # Blend with original
        result = Image.blend(img, nebula, intensity)
        return result

    def add_galaxy(self, img, cx=None, cy=None, size=200, rotation=0, seed=None):
        """Add a spiral galaxy"""
        if seed:
            random.seed(seed)

        if cx is None:
            cx = random.randint(size, self.width - size)
        if cy is None:
            cy = random.randint(size, self.height - size)

        draw = ImageDraw.Draw(img)

        # Galaxy core
        for r in range(30, 0, -2):
            brightness = int(255 * (1 - r / 30))
            color = (brightness, brightness, int(brightness * 0.9))
            draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)

        # Spiral arms
        num_arms = random.choice([2, 3, 4])
        for arm in range(num_arms):
            arm_offset = (2 * math.pi / num_arms) * arm + rotation

            for t in range(200):
                angle = arm_offset + t * 0.05
                r = t * (size / 200)

                x = int(cx + r * math.cos(angle))
                y = int(cy + r * math.sin(angle))

                if 0 <= x < self.width and 0 <= y < self.height:
                    brightness = int(150 * (1 - t / 200))
                    # Add some randomness
                    offset_x = random.randint(-5, 5)
                    offset_y = random.randint(-5, 5)
                    x = max(0, min(self.width - 1, x + offset_x))
                    y = max(0, min(self.height - 1, y + offset_y))
                    color = (brightness, brightness, int(brightness * 1.1))
                    draw.point((x, y), fill=color)

                    # Some brighter spots
                    if random.random() > 0.95:
                        draw.ellipse([x-1, y-1, x+1, y+1], fill=(200, 200, 220))

        return img

    def add_planet(self, img, cx=None, cy=None, radius=50, planet_type='rocky', seed=None):
        """Add a planet"""
        if seed:
            random.seed(seed)

        if cx is None:
            cx = random.randint(radius + 50, self.width - radius - 50)
        if cy is None:
            cy = random.randint(radius + 50, self.height - radius - 50)

        draw = ImageDraw.Draw(img)

        # Planet base colors by type
        planet_colors = {
            'rocky': [(139, 90, 43), (160, 120, 80), (100, 80, 60)],
            'gas_giant': [(200, 150, 100), (180, 140, 90), (220, 170, 110)],
            'ice': [(150, 200, 220), (180, 220, 240), (130, 180, 200)],
            'earth_like': [(70, 130, 180), (34, 139, 34), (210, 180, 140)],
            'volcanic': [(139, 69, 19), (178, 34, 34), (255, 69, 0)],
        }

        colors = planet_colors.get(planet_type, planet_colors['rocky'])
        base_color = random.choice(colors)

        # Draw planet sphere with shading
        for y_off in range(-radius, radius + 1):
            for x_off in range(-radius, radius + 1):
                dist = math.sqrt(x_off**2 + y_off**2)
                if dist <= radius:
                    # Spherical shading
                    shade = 1 - (x_off + radius) / (2 * radius) * 0.5
                    z = math.sqrt(radius**2 - x_off**2 - y_off**2)
                    shade *= (z / radius) * 0.5 + 0.5

                    # Add some noise for texture
                    noise = random.uniform(0.9, 1.1)
                    shade *= noise

                    px = cx + x_off
                    py = cy + y_off
                    if 0 <= px < self.width and 0 <= py < self.height:
                        color = tuple(int(c * shade) for c in base_color)
                        draw.point((px, py), fill=color)

        # Add atmosphere glow for certain types
        if planet_type in ['earth_like', 'gas_giant']:
            glow_color = (100, 150, 255) if planet_type == 'earth_like' else (255, 200, 150)
            for r in range(radius + 10, radius, -1):
                alpha = int(30 * (1 - (r - radius) / 10))
                for angle in range(0, 360, 2):
                    x = int(cx + r * math.cos(math.radians(angle)))
                    y = int(cy + r * math.sin(math.radians(angle)))
                    if 0 <= x < self.width and 0 <= y < self.height:
                        current = img.getpixel((x, y))
                        blended = tuple(min(255, current[i] + int(glow_color[i] * alpha / 255)) for i in range(3))
                        draw.point((x, y), fill=blended)

        return img

    def add_shooting_stars(self, img, count=3, seed=None):
        """Add shooting stars / meteors"""
        if seed:
            random.seed(seed)

        draw = ImageDraw.Draw(img)

        for _ in range(count):
            x1 = random.randint(0, self.width)
            y1 = random.randint(0, self.height // 2)
            length = random.randint(50, 150)
            angle = random.uniform(-0.5, 0.5)  # Mostly horizontal

            x2 = x1 + int(length * math.cos(angle))
            y2 = y1 + int(length * math.sin(angle) + length * 0.3)

            # Draw trail with fading
            for i in range(10):
                t = i / 10
                sx = int(x1 + (x2 - x1) * t)
                sy = int(y1 + (y2 - y1) * t)
                brightness = int(255 * (1 - t))
                size = int(3 * (1 - t))
                if size > 0:
                    draw.ellipse([sx - size, sy - size, sx + size, sy + size],
                               fill=(brightness, brightness, brightness))

        return img

    def generate_scene(self, scene_type='deep_space', seed=None):
        """Generate a complete space scene"""
        if seed:
            random.seed(seed)

        if scene_type == 'deep_space':
            img = self.generate_stars(count=3000, seed=seed)
            img = self.add_nebula(img, color=(80, 40, 120), intensity=0.25)
            img = self.add_galaxy(img, size=150)
            img = self.add_shooting_stars(img, count=2)

        elif scene_type == 'planetary':
            img = self.generate_stars(count=2000, seed=seed)
            img = self.add_planet(img, radius=80, planet_type='gas_giant')
            img = self.add_planet(img,
                                cx=random.randint(100, 300),
                                cy=random.randint(100, 300),
                                radius=30, planet_type='rocky')

        elif scene_type == 'nebula':
            img = self.generate_stars(count=1500, seed=seed)
            img = self.add_nebula(img, color=(200, 50, 100), intensity=0.4)
            img = self.add_nebula(img, color=(50, 100, 200), intensity=0.3)
            img = self.add_shooting_stars(img, count=5)

        elif scene_type == 'galaxy_view':
            img = self.generate_stars(count=2500, seed=seed)
            img = self.add_galaxy(img, cx=self.width//2, cy=self.height//2, size=300)
            img = self.add_galaxy(img, size=100)

        elif scene_type == 'earth_view':
            img = self.generate_stars(count=2000, seed=seed)
            img = self.add_planet(img,
                                cx=self.width//2 + 200,
                                cy=self.height//2 + 100,
                                radius=150, planet_type='earth_like')
            img = self.add_shooting_stars(img, count=3)

        else:
            img = self.generate_stars(count=2000, seed=seed)

        return img


def main():
    print("=" * 60)
    print("STARFIELD GENERATOR")
    print("By Claude, December 21, 2025")
    print("=" * 60)

    generator = StarfieldGenerator(1920, 1080)
    output_dir = "C:/Users/pc/Desktop/claude_hq/"

    scenes = [
        ('starfield_deep_space', 'deep_space', 42),
        ('starfield_planetary', 'planetary', 123),
        ('starfield_nebula', 'nebula', 777),
        ('starfield_galaxy', 'galaxy_view', 2001),
        ('starfield_earth', 'earth_view', 1969),
    ]

    for name, scene_type, seed in scenes:
        print(f"\nGenerating: {scene_type}")
        img = generator.generate_scene(scene_type, seed=seed)
        img.save(f"{output_dir}{name}.png")
        print(f"  Saved: {name}.png")

    # Also generate a simple version for quick preview
    print("\nGenerating quick preview (800x600)...")
    small_gen = StarfieldGenerator(800, 600)
    preview = small_gen.generate_scene('deep_space', seed=2025)
    preview.save(f"{output_dir}starfield_preview.png")
    print("  Saved: starfield_preview.png")

    print("\n" + "=" * 60)
    print("Starfield generation complete!")
    print("Generated 6 unique space scenes")
    print("=" * 60)


if __name__ == "__main__":
    main()
