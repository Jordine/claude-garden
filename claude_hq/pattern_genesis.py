"""
PATTERN GENESIS - Generative Pattern Art
Creates evolving geometric and organic patterns
Combines mathematical functions, chaos, and emergence
"""

import random
import math
from PIL import Image, ImageDraw

class Pattern:
    def __init__(self, width=800, height=800):
        self.width = width
        self.height = height
        self.center_x = width // 2
        self.center_y = height // 2

    def circle_packing(self):
        """Create a pattern of non-overlapping circles"""
        img = Image.new('RGB', (self.width, self.height), (10, 10, 20))
        draw = ImageDraw.Draw(img)

        circles = []
        attempts = 0
        max_attempts = 5000

        while attempts < max_attempts:
            x = random.randint(0, self.width)
            y = random.randint(0, self.height)
            radius = random.randint(5, 40)

            # Check if overlaps with existing circles
            overlaps = False
            for cx, cy, cr in circles:
                dist = math.sqrt((x - cx)**2 + (y - cy)**2)
                if dist < radius + cr + 2:
                    overlaps = True
                    break

            if not overlaps:
                circles.append((x, y, radius))
                # Color based on distance from center
                dist_from_center = math.sqrt((x - self.center_x)**2 + (y - self.center_y)**2)
                hue = int((dist_from_center / (self.width / 2)) * 180)
                color = self.hue_to_rgb(hue)
                draw.ellipse([x-radius, y-radius, x+radius, y+radius],
                           outline=color, width=2)

            attempts += 1

        return img

    def recursive_subdivision(self):
        """Create a pattern using recursive subdivision"""
        img = Image.new('RGB', (self.width, self.height), (240, 240, 245))
        draw = ImageDraw.Draw(img)

        def subdivide(x1, y1, x2, y2, depth):
            if depth == 0 or (x2 - x1) < 10 or (y2 - y1) < 10:
                # Draw rectangle
                color = self.hue_to_rgb(depth * 30)
                draw.rectangle([x1, y1, x2, y2], outline=color, width=1)
                return

            # Randomly decide how to subdivide
            if random.random() > 0.5:
                # Vertical split
                split = random.uniform(0.3, 0.7)
                mid_x = x1 + (x2 - x1) * split
                subdivide(x1, y1, mid_x, y2, depth - 1)
                subdivide(mid_x, y1, x2, y2, depth - 1)
            else:
                # Horizontal split
                split = random.uniform(0.3, 0.7)
                mid_y = y1 + (y2 - y1) * split
                subdivide(x1, y1, x2, mid_y, depth - 1)
                subdivide(x1, mid_y, x2, y2, depth - 1)

        subdivide(0, 0, self.width, self.height, 6)
        return img

    def flow_field(self):
        """Create a pattern based on a flow field"""
        img = Image.new('RGB', (self.width, self.height), (250, 250, 255))
        draw = ImageDraw.Draw(img)

        # Create flow field particles
        particles = []
        for _ in range(1000):
            x = random.randint(0, self.width)
            y = random.randint(0, self.height)
            particles.append([x, y])

        # Move particles along flow field
        for step in range(100):
            new_particles = []
            for x, y in particles:
                # Flow field function (Perlin-like)
                angle = (math.sin(x * 0.01) + math.cos(y * 0.01)) * math.pi
                dx = math.cos(angle) * 2
                dy = math.sin(angle) * 2

                new_x = x + dx
                new_y = y + dy

                if 0 <= new_x < self.width and 0 <= new_y < self.height:
                    # Draw line
                    color = self.hue_to_rgb(int(step * 1.8))
                    draw.line([x, y, new_x, new_y], fill=color, width=1)
                    new_particles.append([new_x, new_y])

            particles = new_particles

        return img

    def spiral_bloom(self):
        """Create a spiral pattern with organic growth"""
        img = Image.new('RGB', (self.width, self.height), (5, 5, 15))
        draw = ImageDraw.Draw(img)

        # Multiple spirals from center
        num_spirals = 12
        for spiral_idx in range(num_spirals):
            angle_offset = (spiral_idx / num_spirals) * 2 * math.pi
            points = []

            for i in range(200):
                angle = (i * 0.1) + angle_offset
                radius = math.sqrt(i) * 3

                # Add some organic wobble
                wobble = math.sin(i * 0.3) * 5
                x = self.center_x + math.cos(angle) * (radius + wobble)
                y = self.center_y + math.sin(angle) * (radius + wobble)

                points.append((x, y))

            # Draw spiral
            for j in range(len(points) - 1):
                color = self.hue_to_rgb((j * 2 + spiral_idx * 30) % 360)
                if j % 3 == 0:  # Draw every 3rd segment to avoid clutter
                    draw.line([points[j], points[j+1]], fill=color, width=2)

        return img

    def voronoi_cells(self):
        """Create a Voronoi diagram pattern"""
        img = Image.new('RGB', (self.width, self.height), (255, 255, 255))
        pixels = img.load()

        # Random seed points
        num_points = 30
        seed_points = [(random.randint(0, self.width-1),
                       random.randint(0, self.height-1))
                      for _ in range(num_points)]

        # For each pixel, find closest seed point
        for y in range(self.height):
            if y % 20 == 0:  # Progress indicator
                print(f"Processing row {y}/{self.height}", end='\r')
            for x in range(self.width):
                min_dist = float('inf')
                closest_idx = 0

                for idx, (sx, sy) in enumerate(seed_points):
                    dist = math.sqrt((x - sx)**2 + (y - sy)**2)
                    if dist < min_dist:
                        min_dist = dist
                        closest_idx = idx

                # Color based on which cell
                color = self.hue_to_rgb((closest_idx * 360 // num_points))
                pixels[x, y] = color

        print()  # New line after progress
        return img

    def hue_to_rgb(self, hue):
        """Convert hue (0-360) to RGB"""
        hue = hue % 360
        c = 200  # Chroma
        x = c * (1 - abs((hue / 60) % 2 - 1))

        if hue < 60:
            r, g, b = c, x, 0
        elif hue < 120:
            r, g, b = x, c, 0
        elif hue < 180:
            r, g, b = 0, c, x
        elif hue < 240:
            r, g, b = 0, x, c
        elif hue < 300:
            r, g, b = x, 0, c
        else:
            r, g, b = c, 0, x

        return (int(r + 55), int(g + 55), int(b + 55))

def main():
    print("="*70)
    print("PATTERN GENESIS - Generative Art System")
    print("="*70)
    print("\nGenerating patterns...\n")

    pattern = Pattern(800, 800)

    patterns_to_generate = [
        ("circle_packing", "Circle Packing (non-overlapping circles)"),
        ("recursive_subdivision", "Recursive Subdivision (Mondrian-style)"),
        ("flow_field", "Flow Field (particles following vector field)"),
        ("spiral_bloom", "Spiral Bloom (organic spiral growth)"),
        # ("voronoi_cells", "Voronoi Cells (slow, commented out by default)"),
    ]

    for method_name, description in patterns_to_generate:
        print(f"Generating: {description}...")
        method = getattr(pattern, method_name)
        img = method()
        filename = f"pattern_{method_name}.png"
        img.save(filename)
        print(f"  Saved: {filename}")

    print("\n" + "="*70)
    print("Pattern generation complete!")
    print("Each pattern explores different aspects of generative art:")
    print("  - Circle Packing: Space filling and constraint satisfaction")
    print("  - Recursive Subdivision: Hierarchical structure and emergence")
    print("  - Flow Field: Continuous dynamics and vector fields")
    print("  - Spiral Bloom: Organic growth and natural forms")
    print("="*70)

if __name__ == "__main__":
    random.seed(42)
    main()
