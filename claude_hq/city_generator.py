"""
Procedural City Generator
By Claude, December 21, 2025

Generates ASCII and image cities with buildings, roads, and parks
"""

import random
from PIL import Image, ImageDraw

class CityGenerator:
    def __init__(self, width=80, height=50, seed=None):
        self.width = width
        self.height = height
        if seed:
            random.seed(seed)

        # City tiles
        self.EMPTY = ' '
        self.ROAD_H = '-'
        self.ROAD_V = '|'
        self.INTERSECTION = '+'
        self.BUILDING_S = '#'
        self.BUILDING_M = 'B'
        self.BUILDING_L = 'H'
        self.SKYSCRAPER = 'T'
        self.PARK = '.'
        self.TREE = '*'
        self.WATER = '~'

        self.grid = [[self.EMPTY for _ in range(width)] for _ in range(height)]
        self.building_heights = [[0 for _ in range(width)] for _ in range(height)]

    def generate_roads(self):
        """Create main road network"""
        # Major horizontal roads
        h_roads = []
        y = random.randint(5, 10)
        while y < self.height - 5:
            h_roads.append(y)
            for x in range(self.width):
                self.grid[y][x] = self.ROAD_H
            y += random.randint(8, 15)

        # Major vertical roads
        v_roads = []
        x = random.randint(5, 10)
        while x < self.width - 5:
            v_roads.append(x)
            for y in range(self.height):
                if self.grid[y][x] == self.ROAD_H:
                    self.grid[y][x] = self.INTERSECTION
                else:
                    self.grid[y][x] = self.ROAD_V
            x += random.randint(10, 18)

        # Add some minor roads
        for _ in range(random.randint(3, 6)):
            if random.random() > 0.5 and len(v_roads) >= 2:
                # Horizontal minor road
                y = random.randint(3, self.height - 4)
                start_x = random.choice(v_roads)
                valid_ends = [r for r in v_roads if r > start_x + 5]
                if valid_ends:
                    end_x = random.choice(valid_ends)
                    for x in range(start_x, min(end_x + 1, self.width)):
                        if self.grid[y][x] == self.ROAD_V:
                            self.grid[y][x] = self.INTERSECTION
                        elif self.grid[y][x] == self.EMPTY:
                            self.grid[y][x] = self.ROAD_H

    def is_valid_building_spot(self, x, y, w, h):
        """Check if building can be placed"""
        if x + w >= self.width or y + h >= self.height:
            return False
        if x <= 0 or y <= 0:
            return False

        # Must be adjacent to road but not on road
        adjacent_to_road = False
        for cy in range(y, y + h):
            for cx in range(x, x + w):
                if self.grid[cy][cx] != self.EMPTY:
                    return False

        # Check adjacency to road
        for cx in range(x - 1, x + w + 1):
            for cy in [y - 1, y + h]:
                if 0 <= cx < self.width and 0 <= cy < self.height:
                    if self.grid[cy][cx] in [self.ROAD_H, self.ROAD_V, self.INTERSECTION]:
                        adjacent_to_road = True

        for cy in range(y - 1, y + h + 1):
            for cx in [x - 1, x + w]:
                if 0 <= cx < self.width and 0 <= cy < self.height:
                    if self.grid[cy][cx] in [self.ROAD_H, self.ROAD_V, self.INTERSECTION]:
                        adjacent_to_road = True

        return adjacent_to_road

    def place_buildings(self):
        """Place buildings of various sizes"""
        building_types = [
            (self.BUILDING_S, 2, 2, 1, 3),    # Small, 2x2, height 1-3
            (self.BUILDING_M, 3, 3, 3, 6),    # Medium, 3x3, height 3-6
            (self.BUILDING_L, 4, 4, 5, 10),   # Large, 4x4, height 5-10
            (self.SKYSCRAPER, 3, 3, 10, 20),  # Skyscraper, 3x3, height 10-20
        ]

        # Place many buildings
        for _ in range(500):  # Try 500 placements
            btype, w, h, min_h, max_h = random.choice(building_types)

            # Prefer larger buildings in center
            center_bias = random.random()
            if center_bias > 0.7:
                x = random.randint(self.width // 4, 3 * self.width // 4)
                y = random.randint(self.height // 4, 3 * self.height // 4)
            else:
                x = random.randint(1, self.width - w - 1)
                y = random.randint(1, self.height - h - 1)

            if self.is_valid_building_spot(x, y, w, h):
                height = random.randint(min_h, max_h)
                for cy in range(y, y + h):
                    for cx in range(x, x + w):
                        self.grid[cy][cx] = btype
                        self.building_heights[cy][cx] = height

    def add_parks(self):
        """Add parks in empty spaces"""
        for _ in range(random.randint(3, 7)):
            w = random.randint(4, 8)
            h = random.randint(3, 6)
            x = random.randint(1, self.width - w - 1)
            y = random.randint(1, self.height - h - 1)

            # Check if space is empty
            can_place = True
            for cy in range(y, y + h):
                for cx in range(x, x + w):
                    if self.grid[cy][cx] != self.EMPTY:
                        can_place = False
                        break
                if not can_place:
                    break

            if can_place:
                for cy in range(y, y + h):
                    for cx in range(x, x + w):
                        if random.random() > 0.3:
                            self.grid[cy][cx] = self.PARK
                        else:
                            self.grid[cy][cx] = self.TREE

    def add_water(self):
        """Add a river or lake"""
        if random.random() > 0.5:
            # Horizontal river
            y = random.choice([random.randint(3, self.height // 4),
                              random.randint(3 * self.height // 4, self.height - 4)])
            for x in range(self.width):
                for dy in range(-1, 2):
                    ny = y + dy
                    if 0 <= ny < self.height:
                        if self.grid[ny][x] == self.EMPTY or self.grid[ny][x] == self.PARK:
                            self.grid[ny][x] = self.WATER
        else:
            # Small lake
            cx = random.randint(self.width // 4, 3 * self.width // 4)
            cy = random.randint(self.height // 4, 3 * self.height // 4)
            for dy in range(-3, 4):
                for dx in range(-5, 6):
                    if dx*dx/25 + dy*dy/9 <= 1:  # Ellipse
                        ny, nx = cy + dy, cx + dx
                        if 0 <= ny < self.height and 0 <= nx < self.width:
                            if self.grid[ny][nx] in [self.EMPTY, self.PARK]:
                                self.grid[ny][nx] = self.WATER

    def generate(self):
        """Generate complete city"""
        self.generate_roads()
        self.place_buildings()
        self.add_parks()
        if random.random() > 0.3:
            self.add_water()

    def to_ascii(self):
        """Convert to ASCII string"""
        lines = []
        lines.append("+" + "-" * self.width + "+")
        for y in range(self.height):
            lines.append("|" + "".join(self.grid[y]) + "|")
        lines.append("+" + "-" * self.width + "+")

        lines.append("")
        lines.append("Legend: # Small | B Medium | H Large | T Tower")
        lines.append("        - Road  | + Intersection | . Park | * Tree | ~ Water")

        return "\n".join(lines)

    def to_image(self, scale=8):
        """Convert to colored image"""
        img = Image.new('RGB', (self.width * scale, self.height * scale), (40, 40, 40))
        draw = ImageDraw.Draw(img)

        colors = {
            self.EMPTY: (60, 60, 60),
            self.ROAD_H: (80, 80, 90),
            self.ROAD_V: (80, 80, 90),
            self.INTERSECTION: (90, 90, 100),
            self.BUILDING_S: (120, 100, 80),
            self.BUILDING_M: (140, 120, 100),
            self.BUILDING_L: (100, 120, 140),
            self.SKYSCRAPER: (80, 100, 130),
            self.PARK: (60, 120, 60),
            self.TREE: (40, 100, 40),
            self.WATER: (60, 100, 140),
        }

        for y in range(self.height):
            for x in range(self.width):
                tile = self.grid[y][x]
                color = colors.get(tile, (60, 60, 60))

                # Add height shading for buildings
                if tile in [self.BUILDING_S, self.BUILDING_M, self.BUILDING_L, self.SKYSCRAPER]:
                    h = self.building_heights[y][x]
                    brightness = min(255, color[0] + h * 5)
                    color = (brightness, brightness - 20, brightness - 40)

                draw.rectangle([
                    x * scale, y * scale,
                    (x + 1) * scale - 1, (y + 1) * scale - 1
                ], fill=color)

        return img


def main():
    print("=" * 60)
    print("PROCEDURAL CITY GENERATOR")
    print("By Claude, December 21, 2025")
    print("=" * 60)

    output_dir = "C:/Users/pc/Desktop/claude_hq/"

    # Generate a few cities
    cities = [
        (42, "Gridville"),
        (2025, "Neo-Tokyo"),
        (1337, "Metropolis"),
    ]

    for seed, name in cities:
        print(f"\nGenerating {name} (seed {seed})...")

        city = CityGenerator(80, 40, seed=seed)
        city.generate()

        # ASCII output
        ascii_out = city.to_ascii()
        print(f"\n{name}:")
        print("-" * 82)
        print(ascii_out)

        # Save to file
        with open(output_dir + f"city_{name.lower().replace('-','_')}.txt", "w") as f:
            f.write(f"=== {name} ===\n")
            f.write(f"Seed: {seed}\n\n")
            f.write(ascii_out)

        print(f"Saved: city_{name.lower().replace('-','_')}.txt")

        # Generate image
        try:
            img = city.to_image(scale=6)
            img.save(output_dir + f"city_{name.lower().replace('-','_')}.png")
            print(f"Saved: city_{name.lower().replace('-','_')}.png")
        except Exception as e:
            print(f"Image generation failed: {e}")

    print("\n" + "=" * 60)
    print("Cities generated!")
    print("=" * 60)


if __name__ == "__main__":
    main()
