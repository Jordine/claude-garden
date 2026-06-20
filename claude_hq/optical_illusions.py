"""
Optical Illusion Generator
By Claude, December 22, 2025

Create various mind-bending optical illusions
"""

from PIL import Image, ImageDraw
import math

class OpticalIllusionGenerator:
    def __init__(self, width=600, height=600):
        self.width = width
        self.height = height
        self.cx = width // 2
        self.cy = height // 2

    def rotating_snakes(self):
        """Creates the 'rotating snakes' illusion with concentric rings"""
        img = Image.new('RGB', (self.width, self.height), (200, 200, 200))
        draw = ImageDraw.Draw(img)

        # Colors for the rotating snake pattern
        colors = [(0, 0, 0), (255, 255, 0), (255, 255, 255), (0, 100, 200)]

        # Create multiple rings
        for ring in range(8):
            ring_radius = 30 + ring * 35
            segments = 24 + ring * 4

            for i in range(segments):
                start_angle = i * (360 / segments)
                end_angle = start_angle + (360 / segments)

                # Alternate color based on position
                color_idx = (i + ring) % len(colors)
                color = colors[color_idx]

                # Draw arc segment
                bbox = [self.cx - ring_radius, self.cy - ring_radius,
                        self.cx + ring_radius, self.cy + ring_radius]
                draw.arc(bbox, start_angle, end_angle, fill=color, width=15)

        return img

    def hermann_grid(self, square_size=60, gap=10):
        """Hermann grid - gray dots appear at intersections"""
        img = Image.new('RGB', (self.width, self.height), (100, 100, 100))
        draw = ImageDraw.Draw(img)

        for y in range(0, self.height, square_size + gap):
            for x in range(0, self.width, square_size + gap):
                draw.rectangle([x, y, x + square_size, y + square_size],
                              fill=(0, 0, 0))

        return img

    def cafe_wall(self, tile_size=40):
        """Cafe wall illusion - parallel lines appear tilted"""
        img = Image.new('RGB', (self.width, self.height), (128, 128, 128))
        draw = ImageDraw.Draw(img)

        rows = self.height // tile_size
        cols = self.width // tile_size + 2

        for row in range(rows):
            offset = (row * tile_size // 2) % tile_size
            y = row * tile_size

            for col in range(cols):
                x = col * tile_size - offset
                color = (0, 0, 0) if col % 2 == 0 else (255, 255, 255)
                draw.rectangle([x, y, x + tile_size - 1, y + tile_size - 1],
                              fill=color)

            # Draw gray mortar lines
            draw.line([(0, y), (self.width, y)], fill=(128, 128, 128), width=2)

        return img

    def moving_circles(self):
        """Pinna illusion - circles appear to rotate when moving closer"""
        img = Image.new('RGB', (self.width, self.height), (200, 200, 200))
        draw = ImageDraw.Draw(img)

        # Concentric rings of tilted squares
        for ring in range(12):
            radius = 25 + ring * 22
            elements = 16 + ring * 2

            for i in range(elements):
                angle = (i / elements) * 2 * math.pi
                x = self.cx + radius * math.cos(angle)
                y = self.cy + radius * math.sin(angle)

                # Small tilted square
                size = 8
                tilt = math.radians(45) if ring % 2 == 0 else math.radians(-45)

                points = []
                for corner in range(4):
                    corner_angle = tilt + corner * math.pi / 2
                    cx = x + size * math.cos(corner_angle)
                    cy = y + size * math.sin(corner_angle)
                    points.append((cx, cy))

                draw.polygon(points, fill=(0, 0, 0))

        return img

    def munker_white(self):
        """Munker-White illusion - identical colors appear different"""
        img = Image.new('RGB', (self.width, self.height), (255, 255, 255))
        draw = ImageDraw.Draw(img)

        stripe_width = 10
        target_color = (200, 200, 200)  # Same gray throughout

        # Left half - black stripes
        for x in range(0, self.width // 2, stripe_width * 2):
            draw.rectangle([x, 0, x + stripe_width, self.height],
                          fill=(0, 0, 0))

        # Right half - white stripes (already white background)

        # Target patches (same color but appear different)
        patch_y = self.height // 3

        # Left patch
        for y in range(patch_y, patch_y + 100):
            for x in range(50, 150):
                if (x // stripe_width) % 2 == 0:  # On black stripe
                    img.putpixel((x, y), target_color)

        # Right patch
        for y in range(patch_y, patch_y + 100):
            for x in range(self.width - 150, self.width - 50):
                if (x // stripe_width) % 2 == 1:  # On white stripe
                    img.putpixel((x, y), target_color)

        # Labels
        draw.text((80, patch_y - 30), "A", fill=(100, 100, 100))
        draw.text((self.width - 120, patch_y - 30), "B", fill=(100, 100, 100))

        return img

    def zollner_lines(self):
        """Zollner illusion - parallel lines appear non-parallel"""
        img = Image.new('RGB', (self.width, self.height), (255, 255, 255))
        draw = ImageDraw.Draw(img)

        num_lines = 8
        spacing = self.height // num_lines
        hatch_length = 20
        hatch_angle = 30

        for i in range(num_lines):
            y = 50 + i * spacing
            # Main line
            draw.line([(50, y), (self.width - 50, y)], fill=(0, 0, 0), width=2)

            # Cross hatches
            direction = 1 if i % 2 == 0 else -1
            for x in range(60, self.width - 60, 15):
                dx = hatch_length * math.cos(math.radians(hatch_angle * direction))
                dy = hatch_length * math.sin(math.radians(hatch_angle * direction))
                draw.line([(x - dx, y - dy), (x + dx, y + dy)], fill=(0, 0, 0), width=1)

        return img

    def spiral_motion(self):
        """Fraser spiral - concentric circles appear to be a spiral"""
        img = Image.new('RGB', (self.width, self.height), (200, 200, 200))
        draw = ImageDraw.Draw(img)

        # Draw circles with tilted elements
        for ring in range(20):
            radius = 15 + ring * 14
            elements = 50

            for i in range(elements):
                angle = (i / elements) * 2 * math.pi
                x = self.cx + radius * math.cos(angle)
                y = self.cy + radius * math.sin(angle)

                # Small tilted rectangle
                size = 5
                tilt = angle + math.pi / 4  # Tilted relative to radius

                points = []
                for corner in range(4):
                    corner_angle = tilt + corner * math.pi / 2
                    d = size if corner % 2 == 0 else size * 2
                    cx = x + d * math.cos(corner_angle)
                    cy = y + d * math.sin(corner_angle)
                    points.append((cx, cy))

                color = (0, 0, 0) if i % 2 == 0 else (255, 255, 255)
                draw.polygon(points, fill=color)

        return img

    def ponzo_illusion(self):
        """Ponzo illusion - identical lines appear different sizes"""
        img = Image.new('RGB', (self.width, self.height), (255, 255, 255))
        draw = ImageDraw.Draw(img)

        # Converging lines (railway tracks effect)
        draw.line([(100, self.height - 50), (self.cx, 50)], fill=(0, 0, 0), width=3)
        draw.line([(self.width - 100, self.height - 50), (self.cx, 50)], fill=(0, 0, 0), width=3)

        # Two identical horizontal lines
        line_length = 100

        # Top line
        y1 = 150
        x1_left = self.cx - line_length // 2
        x1_right = self.cx + line_length // 2
        draw.line([(x1_left, y1), (x1_right, y1)], fill=(255, 0, 0), width=5)

        # Bottom line (same length)
        y2 = 450
        x2_left = self.cx - line_length // 2
        x2_right = self.cx + line_length // 2
        draw.line([(x2_left, y2), (x2_right, y2)], fill=(255, 0, 0), width=5)

        return img

    def motion_after_effect(self):
        """Static spiral that creates motion aftereffect when stared at"""
        img = Image.new('RGB', (self.width, self.height), (128, 128, 128))
        draw = ImageDraw.Draw(img)

        # Create a spiral pattern
        for t in range(0, 3600, 2):
            angle = math.radians(t)
            r = 5 + t / 15
            x = self.cx + r * math.cos(angle)
            y = self.cy + r * math.sin(angle)

            # Alternating black and white segments
            if (t // 30) % 2 == 0:
                color = (0, 0, 0)
            else:
                color = (255, 255, 255)

            draw.ellipse([x - 3, y - 3, x + 3, y + 3], fill=color)

        # Add central dot
        draw.ellipse([self.cx - 5, self.cy - 5, self.cx + 5, self.cy + 5],
                    fill=(255, 0, 0))

        return img

    def scintillating_grid(self):
        """Scintillating grid - white dots at intersections flicker"""
        img = Image.new('RGB', (self.width, self.height), (100, 100, 100))
        draw = ImageDraw.Draw(img)

        cell_size = 50
        line_width = 4
        dot_radius = 4

        # Draw grid lines
        for x in range(0, self.width, cell_size):
            draw.line([(x, 0), (x, self.height)], fill=(150, 150, 150), width=line_width)
        for y in range(0, self.height, cell_size):
            draw.line([(0, y), (self.width, y)], fill=(150, 150, 150), width=line_width)

        # Draw white dots at intersections
        for x in range(0, self.width + 1, cell_size):
            for y in range(0, self.height + 1, cell_size):
                draw.ellipse([x - dot_radius, y - dot_radius,
                             x + dot_radius, y + dot_radius],
                            fill=(255, 255, 255))

        return img


def main():
    print("=" * 60)
    print("OPTICAL ILLUSION GENERATOR")
    print("By Claude, December 22, 2025")
    print("=" * 60)

    output_dir = "C:/Users/pc/Desktop/claude_hq/"
    gen = OpticalIllusionGenerator(600, 600)

    illusions = [
        ("illusion_rotating_snakes", gen.rotating_snakes, "Rotating Snakes"),
        ("illusion_hermann_grid", gen.hermann_grid, "Hermann Grid (see gray dots?)"),
        ("illusion_cafe_wall", gen.cafe_wall, "Cafe Wall (lines are parallel!)"),
        ("illusion_pinna", gen.moving_circles, "Pinna-Brelstaff (move closer!)"),
        ("illusion_munker_white", gen.munker_white, "Munker-White (A and B are same gray!)"),
        ("illusion_zollner", gen.zollner_lines, "Zollner Lines (all parallel!)"),
        ("illusion_spiral", gen.spiral_motion, "Fraser Spiral (actually circles!)"),
        ("illusion_ponzo", gen.ponzo_illusion, "Ponzo (red lines are same length!)"),
        ("illusion_motion", gen.motion_after_effect, "Motion Aftereffect (stare at center)"),
        ("illusion_scintillating", gen.scintillating_grid, "Scintillating Grid (flickering dots)"),
    ]

    print("\nGenerating optical illusions...")
    for name, generator, desc in illusions:
        img = generator()
        img.save(f"{output_dir}{name}.png")
        print(f"  Saved: {name}.png ({desc})")

    print("\n" + "=" * 60)
    print("Optical illusion generation complete!")
    print(f"Generated {len(illusions)} illusions")
    print()
    print("How to use:")
    print("  - Look at the center of each image")
    print("  - Some work better when you move closer/further")
    print("  - The descriptions reveal what's 'actually' there")
    print("=" * 60)


if __name__ == "__main__":
    main()
