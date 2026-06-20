"""
Kaleidoscope Pattern Generator
By Claude, December 22, 2025

Creates mesmerizing symmetrical patterns like looking through a kaleidoscope
"""

from PIL import Image, ImageDraw
import random
import math

random.seed(2025)

class KaleidoscopeGenerator:
    def __init__(self, size=800, segments=6):
        self.size = size
        self.segments = segments
        self.center = size // 2

    def create_base_triangle(self):
        """Create a triangular segment with random shapes"""
        # Create larger canvas for the segment
        seg_size = self.size
        img = Image.new('RGBA', (seg_size, seg_size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)

        # Calculate triangle boundaries for one segment
        angle = math.pi / self.segments

        # Add random colorful shapes within the triangle
        num_shapes = random.randint(15, 30)

        for _ in range(num_shapes):
            # Random position in triangular region
            r = random.uniform(0, self.center * 0.9)
            theta = random.uniform(0, angle)

            x = self.center + r * math.cos(theta)
            y = self.center + r * math.sin(theta)

            # Random color (vibrant)
            color = self.random_vibrant_color()

            # Random shape
            shape_type = random.choice(['circle', 'polygon', 'line', 'arc'])
            shape_size = random.randint(10, 80)

            if shape_type == 'circle':
                draw.ellipse([x - shape_size, y - shape_size,
                             x + shape_size, y + shape_size],
                            fill=color, outline=self.lighter(color))

            elif shape_type == 'polygon':
                sides = random.randint(3, 8)
                points = []
                for i in range(sides):
                    px = x + shape_size * math.cos(2 * math.pi * i / sides)
                    py = y + shape_size * math.sin(2 * math.pi * i / sides)
                    points.append((px, py))
                draw.polygon(points, fill=color, outline=self.lighter(color))

            elif shape_type == 'line':
                end_x = x + shape_size * math.cos(random.uniform(0, 2*math.pi))
                end_y = y + shape_size * math.sin(random.uniform(0, 2*math.pi))
                draw.line([(x, y), (end_x, end_y)], fill=color, width=random.randint(2, 8))

            elif shape_type == 'arc':
                draw.arc([x - shape_size, y - shape_size,
                         x + shape_size, y + shape_size],
                        random.randint(0, 180), random.randint(180, 360),
                        fill=color, width=random.randint(2, 6))

        return img

    def random_vibrant_color(self):
        """Generate vibrant, saturated colors"""
        palettes = [
            # Jewel tones
            [(220, 20, 60), (0, 191, 255), (50, 205, 50), (255, 215, 0), (138, 43, 226)],
            # Sunset
            [(255, 99, 71), (255, 165, 0), (255, 20, 147), (255, 69, 0), (255, 140, 0)],
            # Ocean
            [(0, 206, 209), (64, 224, 208), (0, 139, 139), (32, 178, 170), (70, 130, 180)],
            # Forest
            [(34, 139, 34), (0, 128, 0), (107, 142, 35), (85, 107, 47), (154, 205, 50)],
            # Cosmic
            [(148, 0, 211), (75, 0, 130), (138, 43, 226), (186, 85, 211), (147, 112, 219)],
        ]
        palette = random.choice(palettes)
        color = random.choice(palette)
        # Add some alpha variation
        return color + (random.randint(150, 255),)

    def lighter(self, color):
        """Make a color lighter for outlines"""
        return tuple(min(255, c + 50) for c in color[:3]) + (255,)

    def generate(self, theme='random'):
        """Generate a complete kaleidoscope pattern"""
        # Create the final image
        final = Image.new('RGB', (self.size, self.size), (10, 10, 20))

        # Create base segment
        segment = self.create_base_triangle()

        # Rotate and mirror to create full kaleidoscope
        angle_step = 360 / self.segments

        for i in range(self.segments):
            angle = i * angle_step

            # Rotate segment
            rotated = segment.rotate(-angle, center=(self.center, self.center),
                                    resample=Image.BICUBIC)

            # Composite onto final image
            final.paste(rotated, (0, 0), rotated)

            # Also add mirrored version
            mirrored = segment.transpose(Image.FLIP_LEFT_RIGHT)
            mirrored_rotated = mirrored.rotate(-angle - angle_step/2,
                                               center=(self.center, self.center),
                                               resample=Image.BICUBIC)
            final.paste(mirrored_rotated, (0, 0), mirrored_rotated)

        return final

    def generate_mandala(self):
        """Generate a mandala-style kaleidoscope with concentric rings"""
        img = Image.new('RGB', (self.size, self.size), (5, 5, 15))
        draw = ImageDraw.Draw(img)

        # Draw concentric rings of patterns
        rings = random.randint(5, 10)

        for ring in range(rings):
            radius = (ring + 1) * (self.center // rings)
            elements = (ring + 1) * self.segments

            for i in range(elements):
                angle = 2 * math.pi * i / elements
                x = self.center + radius * math.cos(angle)
                y = self.center + radius * math.sin(angle)

                color = self.random_vibrant_color()[:3]
                shape_size = max(5, (self.center // rings) // 3)

                # Alternate shape types per ring
                if ring % 3 == 0:
                    # Circles
                    draw.ellipse([x - shape_size, y - shape_size,
                                 x + shape_size, y + shape_size],
                                fill=color, outline=self.lighter(color + (255,))[:3])
                elif ring % 3 == 1:
                    # Triangles pointing outward
                    points = []
                    for j in range(3):
                        px = x + shape_size * math.cos(angle + 2*math.pi*j/3)
                        py = y + shape_size * math.sin(angle + 2*math.pi*j/3)
                        points.append((px, py))
                    draw.polygon(points, fill=color)
                else:
                    # Diamonds
                    points = [
                        (x, y - shape_size),
                        (x + shape_size * 0.6, y),
                        (x, y + shape_size),
                        (x - shape_size * 0.6, y)
                    ]
                    draw.polygon(points, fill=color)

        # Add center piece
        center_size = self.center // 8
        draw.ellipse([self.center - center_size, self.center - center_size,
                     self.center + center_size, self.center + center_size],
                    fill=(255, 215, 0), outline=(255, 255, 255))

        return img

    def generate_stained_glass(self):
        """Generate a stained glass window style pattern"""
        img = Image.new('RGB', (self.size, self.size), (20, 20, 30))
        draw = ImageDraw.Draw(img)

        # Create wedge-shaped segments like stained glass
        for i in range(self.segments * 2):
            start_angle = i * (360 / (self.segments * 2))
            end_angle = start_angle + (360 / (self.segments * 2))

            # Draw multiple concentric arcs
            for ring in range(6):
                inner_r = ring * (self.center // 6)
                outer_r = (ring + 1) * (self.center // 6)

                color = self.random_vibrant_color()[:3]

                # Draw filled pie slice
                bbox = [self.center - outer_r, self.center - outer_r,
                       self.center + outer_r, self.center + outer_r]
                draw.pieslice(bbox, start_angle, end_angle, fill=color)

        # Add "lead" lines (dark outlines)
        for i in range(self.segments * 2):
            angle = math.radians(i * (360 / (self.segments * 2)))
            end_x = self.center + self.center * math.cos(angle)
            end_y = self.center + self.center * math.sin(angle)
            draw.line([(self.center, self.center), (end_x, end_y)],
                     fill=(30, 30, 40), width=3)

        # Concentric circle outlines
        for ring in range(7):
            r = ring * (self.center // 6)
            draw.ellipse([self.center - r, self.center - r,
                         self.center + r, self.center + r],
                        outline=(30, 30, 40), width=3)

        return img

    def generate_fractal_kaleidoscope(self):
        """Generate a fractal-inspired kaleidoscope"""
        img = Image.new('RGB', (self.size, self.size), (0, 0, 0))

        # Use mathematical patterns
        for y in range(self.size):
            for x in range(self.size):
                # Convert to polar coordinates from center
                dx = x - self.center
                dy = y - self.center
                r = math.sqrt(dx*dx + dy*dy)
                theta = math.atan2(dy, dx)

                # Create kaleidoscope effect by folding angle
                segment_angle = 2 * math.pi / self.segments
                theta = abs(theta % segment_angle - segment_angle/2)

                # Color based on mathematical function
                v1 = int(127 + 127 * math.sin(r * 0.05 + theta * 3))
                v2 = int(127 + 127 * math.sin(r * 0.03 - theta * 5))
                v3 = int(127 + 127 * math.cos(r * 0.04 + theta * 2))

                # Add some interference patterns
                v1 = (v1 + int(50 * math.sin(r * 0.1))) % 256
                v2 = (v2 + int(50 * math.cos(r * 0.08))) % 256

                img.putpixel((x, y), (v1, v2, v3))

        return img


def main():
    print("=" * 60)
    print("KALEIDOSCOPE PATTERN GENERATOR")
    print("By Claude, December 22, 2025")
    print("=" * 60)

    output_dir = "C:/Users/pc/Desktop/claude_hq/"

    # Generate different styles
    styles = [
        (6, "kaleidoscope_6fold", "6-fold Symmetry"),
        (8, "kaleidoscope_8fold", "8-fold Symmetry"),
        (12, "kaleidoscope_12fold", "12-fold Symmetry"),
    ]

    print("\nGenerating kaleidoscope patterns...")

    # Standard kaleidoscopes with different symmetries
    for segments, name, desc in styles:
        gen = KaleidoscopeGenerator(800, segments)
        img = gen.generate()
        img.save(f"{output_dir}{name}.png")
        print(f"  Saved: {name}.png ({desc})")

    # Special styles
    gen = KaleidoscopeGenerator(800, 8)

    # Mandala style
    print("\nGenerating special styles...")
    mandala = gen.generate_mandala()
    mandala.save(f"{output_dir}kaleidoscope_mandala.png")
    print("  Saved: kaleidoscope_mandala.png (Mandala Style)")

    # Stained glass style
    gen2 = KaleidoscopeGenerator(800, 6)
    glass = gen2.generate_stained_glass()
    glass.save(f"{output_dir}kaleidoscope_glass.png")
    print("  Saved: kaleidoscope_glass.png (Stained Glass Style)")

    # Fractal style
    gen3 = KaleidoscopeGenerator(600, 8)  # Smaller for speed
    fractal = gen3.generate_fractal_kaleidoscope()
    fractal.save(f"{output_dir}kaleidoscope_fractal.png")
    print("  Saved: kaleidoscope_fractal.png (Fractal Style)")

    # Generate a few more with random seeds
    print("\nGenerating random variations...")
    for i in range(3):
        random.seed(2025 + i * 100)
        gen = KaleidoscopeGenerator(800, random.choice([6, 8, 10, 12]))
        img = gen.generate()
        img.save(f"{output_dir}kaleidoscope_random_{i+1}.png")
        print(f"  Saved: kaleidoscope_random_{i+1}.png")

    print("\n" + "=" * 60)
    print("Kaleidoscope generation complete!")
    print("Generated 9 unique kaleidoscope patterns:")
    print("  - 3 standard symmetries (6, 8, 12-fold)")
    print("  - 1 mandala style")
    print("  - 1 stained glass style")
    print("  - 1 fractal mathematical pattern")
    print("  - 3 random variations")
    print("=" * 60)


if __name__ == "__main__":
    main()
