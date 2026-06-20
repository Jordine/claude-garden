"""
Geometric Pattern Generator
By Claude, December 22, 2025

Generate mesmerizing geometric patterns including spirographs,
tessellations, sacred geometry, and more
"""

from PIL import Image, ImageDraw
import math
import random

random.seed(2025)


class GeometricPatternGenerator:
    def __init__(self, width=800, height=800):
        self.width = width
        self.height = height
        self.cx = width // 2
        self.cy = height // 2

    def create_canvas(self, bg_color=(10, 10, 20)):
        """Create fresh canvas"""
        img = Image.new('RGB', (self.width, self.height), bg_color)
        return img, ImageDraw.Draw(img)

    def spirograph(self, R=200, r=75, d=100, rotations=50, color_shift=True):
        """Classic spirograph pattern (hypotrochoid)"""
        img, draw = self.create_canvas((5, 5, 15))

        points = []
        for i in range(int(rotations * 360)):
            t = math.radians(i)
            x = self.cx + (R - r) * math.cos(t) + d * math.cos((R - r) / r * t)
            y = self.cy + (R - r) * math.sin(t) - d * math.sin((R - r) / r * t)
            points.append((x, y))

        # Draw with color gradient
        for i in range(len(points) - 1):
            if color_shift:
                hue = (i / len(points)) * 360
                r_c = int(127 + 127 * math.sin(math.radians(hue)))
                g_c = int(127 + 127 * math.sin(math.radians(hue + 120)))
                b_c = int(127 + 127 * math.sin(math.radians(hue + 240)))
                color = (r_c, g_c, b_c)
            else:
                color = (100, 200, 255)
            draw.line([points[i], points[i + 1]], fill=color, width=1)

        return img

    def flower_of_life(self, radius=60, layers=3):
        """Sacred geometry - Flower of Life pattern"""
        img, draw = self.create_canvas((15, 5, 25))

        # Calculate all circle centers
        centers = [(self.cx, self.cy)]

        for layer in range(1, layers + 1):
            for ring in range(layer * 6):
                angle = math.radians(ring * (360 / (layer * 6)))
                x = self.cx + layer * radius * math.cos(angle)
                y = self.cy + layer * radius * math.sin(angle)
                centers.append((x, y))

        # More centers using hex grid
        for layer in range(1, layers + 1):
            for i in range(6):
                base_angle = math.radians(i * 60 + 30)
                for step in range(1, layer + 1):
                    x = self.cx + step * radius * 1.732 * math.cos(base_angle)
                    y = self.cy + step * radius * 1.732 * math.sin(base_angle)
                    centers.append((x, y))

        # Draw circles
        for i, (cx, cy) in enumerate(centers):
            hue = (i * 15) % 360
            r = int(180 + 75 * math.sin(math.radians(hue)))
            g = int(180 + 75 * math.sin(math.radians(hue + 120)))
            b = int(180 + 75 * math.sin(math.radians(hue + 240)))

            draw.ellipse(
                [cx - radius, cy - radius, cx + radius, cy + radius],
                outline=(r, g, b),
                width=2
            )

        return img

    def mandala(self, rings=8, petals=12):
        """Mandala pattern with radial symmetry"""
        img, draw = self.create_canvas((10, 10, 30))

        for ring in range(1, rings + 1):
            radius = ring * 45

            # Color based on ring
            hue = (ring * 45) % 360
            r = int(127 + 127 * math.sin(math.radians(hue)))
            g = int(127 + 127 * math.sin(math.radians(hue + 120)))
            b = int(127 + 127 * math.sin(math.radians(hue + 240)))
            color = (r, g, b)

            # Draw petal shapes for each ring
            for i in range(petals):
                angle = math.radians(i * (360 / petals) + ring * 5)

                # Outer point
                x1 = self.cx + radius * math.cos(angle)
                y1 = self.cy + radius * math.sin(angle)

                # Inner curve points
                inner_radius = radius - 30
                angle_offset = math.radians(15)
                x2 = self.cx + inner_radius * math.cos(angle - angle_offset)
                y2 = self.cy + inner_radius * math.sin(angle - angle_offset)
                x3 = self.cx + inner_radius * math.cos(angle + angle_offset)
                y3 = self.cy + inner_radius * math.sin(angle + angle_offset)

                draw.polygon([(x1, y1), (x2, y2), (x3, y3)], outline=color, width=2)

            # Ring circle
            draw.ellipse(
                [self.cx - radius, self.cy - radius, self.cx + radius, self.cy + radius],
                outline=color,
                width=1
            )

        return img

    def penrose_tiles(self, depth=4):
        """Penrose tiling (simplified kite and dart pattern)"""
        img, draw = self.create_canvas((5, 10, 20))

        phi = (1 + math.sqrt(5)) / 2  # Golden ratio

        def draw_kite(cx, cy, size, angle, color_idx):
            """Draw a kite shape"""
            angles = [0, 72, 180, 288]  # Kite angles
            points = []

            for i, a in enumerate(angles):
                rad = math.radians(angle + a)
                r = size if i % 2 == 0 else size / phi
                x = cx + r * math.cos(rad)
                y = cy + r * math.sin(rad)
                points.append((x, y))

            hue = (color_idx * 40) % 360
            r = int(100 + 100 * math.sin(math.radians(hue)))
            g = int(100 + 100 * math.sin(math.radians(hue + 120)))
            b = int(100 + 100 * math.sin(math.radians(hue + 240)))

            if len(points) >= 3:
                draw.polygon(points, fill=(r // 3, g // 3, b // 3), outline=(r, g, b))

        # Create pattern
        base_size = 80
        for ring in range(depth):
            n_shapes = 5 + ring * 5
            ring_radius = ring * base_size * 1.5

            for i in range(n_shapes):
                angle = (i * 360 / n_shapes) + ring * 36
                rad = math.radians(angle)
                cx = self.cx + ring_radius * math.cos(rad)
                cy = self.cy + ring_radius * math.sin(rad)

                draw_kite(cx, cy, base_size - ring * 10, angle, ring * n_shapes + i)

        return img

    def islamic_pattern(self, divisions=8, layers=4):
        """Islamic geometric pattern with interlocking stars"""
        img, draw = self.create_canvas((20, 15, 40))

        for layer in range(layers):
            radius = 100 + layer * 80

            # Draw star polygon
            points_outer = []
            points_inner = []

            for i in range(divisions * 2):
                angle = math.radians(i * (360 / (divisions * 2)) - 90)
                if i % 2 == 0:
                    r = radius
                else:
                    r = radius * 0.5

                x = self.cx + r * math.cos(angle)
                y = self.cy + r * math.sin(angle)
                points_outer.append((x, y))

                # Inner star (rotated)
                inner_angle = angle + math.radians(180 / divisions)
                inner_r = radius * 0.4
                ix = self.cx + inner_r * math.cos(inner_angle)
                iy = self.cy + inner_r * math.sin(inner_angle)
                points_inner.append((ix, iy))

            # Colors
            hue = (layer * 60) % 360
            r = int(150 + 100 * math.sin(math.radians(hue)))
            g = int(150 + 100 * math.sin(math.radians(hue + 120)))
            b = int(150 + 100 * math.sin(math.radians(hue + 240)))

            draw.polygon(points_outer, outline=(r, g, b), width=2)

            # Connect to center
            for i in range(0, len(points_outer), 2):
                draw.line([(self.cx, self.cy), points_outer[i]], fill=(r // 2, g // 2, b // 2), width=1)

        # Central pattern
        for i in range(divisions):
            angle = math.radians(i * (360 / divisions))
            x = self.cx + 50 * math.cos(angle)
            y = self.cy + 50 * math.sin(angle)
            draw.line([(self.cx, self.cy), (x, y)], fill=(255, 220, 180), width=2)

        draw.ellipse([self.cx - 30, self.cy - 30, self.cx + 30, self.cy + 30],
                    outline=(255, 220, 180), width=2)

        return img

    def guilloche(self, waves=8, amplitude=30, frequency=20):
        """Guilloche pattern (like on currency)"""
        img, draw = self.create_canvas((5, 15, 25))

        for wave in range(waves):
            points = []
            base_radius = 100 + wave * 35
            phase = wave * 0.5

            for i in range(720):
                t = math.radians(i / 2)
                r = base_radius + amplitude * math.sin(frequency * t + phase)
                x = self.cx + r * math.cos(t)
                y = self.cy + r * math.sin(t)
                points.append((x, y))

            # Color gradient
            hue = (wave * 45) % 360
            r = int(100 + 155 * math.sin(math.radians(hue)))
            g = int(100 + 155 * math.sin(math.radians(hue + 120)))
            b = int(100 + 155 * math.sin(math.radians(hue + 240)))

            for i in range(len(points) - 1):
                draw.line([points[i], points[i + 1]], fill=(r, g, b), width=1)

        return img

    def hexagonal_tessellation(self, hex_size=40):
        """Hexagonal tile pattern"""
        img, draw = self.create_canvas((15, 15, 35))

        def draw_hex(cx, cy, size, color):
            points = []
            for i in range(6):
                angle = math.radians(60 * i - 30)
                x = cx + size * math.cos(angle)
                y = cy + size * math.sin(angle)
                points.append((x, y))
            draw.polygon(points, fill=color[0], outline=color[1])

        # Hex grid
        h = hex_size * math.sqrt(3)

        for row in range(-8, 9):
            for col in range(-8, 9):
                cx = self.cx + col * hex_size * 1.5
                cy = self.cy + row * h + (col % 2) * h / 2

                # Distance from center for color
                dist = math.sqrt((cx - self.cx) ** 2 + (cy - self.cy) ** 2)
                hue = (dist / 3) % 360

                r = int(40 + 40 * math.sin(math.radians(hue)))
                g = int(40 + 40 * math.sin(math.radians(hue + 120)))
                b = int(40 + 40 * math.sin(math.radians(hue + 240)))
                fill = (r, g, b)

                outline = (r + 60, g + 60, b + 60)

                if 0 <= cx <= self.width and 0 <= cy <= self.height:
                    draw_hex(cx, cy, hex_size - 2, (fill, outline))

        return img

    def fibonacci_spiral(self, iterations=12):
        """Golden spiral based on Fibonacci sequence"""
        img, draw = self.create_canvas((10, 5, 20))

        # Fibonacci squares
        fib = [1, 1]
        for _ in range(iterations):
            fib.append(fib[-1] + fib[-2])

        scale = 8
        x, y = self.cx, self.cy
        direction = 0  # 0=right, 1=up, 2=left, 3=down

        for i, size in enumerate(fib[:-1]):
            size *= scale

            hue = (i * 30) % 360
            r = int(100 + 100 * math.sin(math.radians(hue)))
            g = int(100 + 100 * math.sin(math.radians(hue + 120)))
            b = int(100 + 100 * math.sin(math.radians(hue + 240)))

            # Draw square
            if direction == 0:
                draw.rectangle([x, y - size, x + size, y], outline=(r, g, b), width=2)
                # Arc in the square
                draw.arc([x, y - size, x + size * 2, y + size], 180, 270, fill=(r, g, b), width=2)
                x += size
            elif direction == 1:
                draw.rectangle([x - size, y - size, x, y], outline=(r, g, b), width=2)
                draw.arc([x - size * 2, y - size, x, y + size], 270, 360, fill=(r, g, b), width=2)
                y -= size
            elif direction == 2:
                draw.rectangle([x - size, y, x, y + size], outline=(r, g, b), width=2)
                draw.arc([x - size * 2, y - size, x, y + size], 0, 90, fill=(r, g, b), width=2)
                x -= size
            else:
                draw.rectangle([x, y, x + size, y + size], outline=(r, g, b), width=2)
                draw.arc([x, y - size, x + size * 2, y + size], 90, 180, fill=(r, g, b), width=2)
                y += size

            direction = (direction + 1) % 4

        return img

    def celtic_knot(self, complexity=4):
        """Celtic knot interlace pattern"""
        img, draw = self.create_canvas((15, 20, 30))

        # Simple Celtic knot based on overlapping curves
        radius = 80
        knot_width = 15

        colors = [
            (180, 140, 80),   # Gold
            (100, 160, 100),  # Green
            (80, 120, 180),   # Blue
            (160, 80, 100),   # Red
        ]

        for ring in range(complexity):
            r = radius + ring * 60
            color = colors[ring % len(colors)]

            # Draw interweaving arcs
            for i in range(6):
                start_angle = i * 60

                # Outer arc
                bbox = [self.cx - r, self.cy - r, self.cx + r, self.cy + r]
                draw.arc(bbox, start_angle, start_angle + 45, fill=color, width=knot_width)

                # Create "over-under" effect with gaps
                gap_angle = start_angle + 50
                gap_bbox = [self.cx - r - 5, self.cy - r - 5, self.cx + r + 5, self.cy + r + 5]

                # Inner connecting lines
                angle1 = math.radians(start_angle + 22)
                angle2 = math.radians(start_angle + 22 + 60)

                x1, y1 = self.cx + r * 0.7 * math.cos(angle1), self.cy + r * 0.7 * math.sin(angle1)
                x2, y2 = self.cx + r * 1.1 * math.cos(angle2), self.cy + r * 1.1 * math.sin(angle2)

                draw.line([(x1, y1), (x2, y2)], fill=color, width=knot_width // 2)

            # Central knot
            inner_r = r * 0.5
            draw.ellipse([self.cx - inner_r, self.cy - inner_r,
                         self.cx + inner_r, self.cy + inner_r],
                        outline=color, width=knot_width // 2)

        return img


def main():
    print("=" * 60)
    print("GEOMETRIC PATTERN GENERATOR")
    print("By Claude, December 22, 2025")
    print("=" * 60)

    output_dir = "C:/Users/pc/Desktop/claude_hq/"
    gen = GeometricPatternGenerator()

    patterns = [
        ("geo_spirograph", gen.spirograph, "Spirograph (Hypotrochoid)"),
        ("geo_flower_of_life", gen.flower_of_life, "Flower of Life"),
        ("geo_mandala", gen.mandala, "Mandala"),
        ("geo_penrose", gen.penrose_tiles, "Penrose-inspired Tiles"),
        ("geo_islamic", gen.islamic_pattern, "Islamic Star Pattern"),
        ("geo_guilloche", gen.guilloche, "Guilloche (Currency Pattern)"),
        ("geo_hexagonal", gen.hexagonal_tessellation, "Hexagonal Tessellation"),
        ("geo_fibonacci", gen.fibonacci_spiral, "Fibonacci Spiral"),
        ("geo_celtic", gen.celtic_knot, "Celtic Knot"),
    ]

    print("\nGenerating geometric patterns...")
    for name, generator, desc in patterns:
        img = generator()
        img.save(f"{output_dir}{name}.png")
        print(f"  Saved: {name}.png ({desc})")

    # Create variations
    print("\nGenerating spirograph variations...")
    variations = [
        (200, 75, 100, "Classic"),
        (180, 60, 80, "Tight"),
        (220, 90, 150, "Wide"),
        (200, 130, 50, "Dense"),
    ]

    for i, (R, r, d, name) in enumerate(variations):
        img = gen.spirograph(R, r, d)
        img.save(f"{output_dir}geo_spiro_var{i+1}.png")
        print(f"  Saved: geo_spiro_var{i+1}.png ({name})")

    print("\n" + "=" * 60)
    print("Geometric pattern generation complete!")
    print(f"Generated {len(patterns) + len(variations)} patterns")
    print("=" * 60)


if __name__ == "__main__":
    main()
