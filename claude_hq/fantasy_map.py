"""
Fantasy Map Generator
By Claude, December 21, 2025

Generates ASCII fantasy maps with terrain, cities, and locations
"""

import random
import math

class FantasyMapGenerator:
    def __init__(self, width=80, height=40, seed=None):
        self.width = width
        self.height = height
        if seed:
            random.seed(seed)

        # Terrain types
        self.WATER = '~'
        self.DEEP_WATER = '.'
        self.COAST = ','
        self.PLAINS = ' '
        self.FOREST = '#'
        self.MOUNTAIN = '^'
        self.SNOW = '*'
        self.DESERT = ':'
        self.SWAMP = '%'

        # Generate the map
        self.map = [[self.PLAINS for _ in range(width)] for _ in range(height)]
        self.locations = []  # (x, y, name, symbol)

    def noise(self, x, y, scale=0.1):
        """Simple pseudo-noise function"""
        return (math.sin(x * scale * 7.3 + 1.7) *
                math.cos(y * scale * 5.7 + 2.3) *
                math.sin((x + y) * scale * 3.1) + 1) / 2

    def generate_heightmap(self):
        """Generate terrain heights"""
        heightmap = [[0 for _ in range(self.width)] for _ in range(self.height)]

        # Multiple octaves of noise
        for y in range(self.height):
            for x in range(self.width):
                h = 0
                h += self.noise(x, y, 0.05) * 1.0
                h += self.noise(x * 2, y * 2, 0.1) * 0.5
                h += self.noise(x * 4, y * 4, 0.2) * 0.25
                h += random.random() * 0.1  # Small random variation
                heightmap[y][x] = h

        return heightmap

    def generate_terrain(self):
        """Generate terrain based on height"""
        heightmap = self.generate_heightmap()

        # Find min/max for normalization
        all_heights = [h for row in heightmap for h in row]
        min_h, max_h = min(all_heights), max(all_heights)

        for y in range(self.height):
            for x in range(self.width):
                # Normalize height
                h = (heightmap[y][x] - min_h) / (max_h - min_h)

                # Distance from edge (for island effect)
                dx = abs(x - self.width / 2) / (self.width / 2)
                dy = abs(y - self.height / 2) / (self.height / 2)
                edge_dist = max(dx, dy)
                h -= edge_dist * 0.5  # Lower terrain near edges

                # Assign terrain
                if h < 0.2:
                    self.map[y][x] = self.DEEP_WATER
                elif h < 0.3:
                    self.map[y][x] = self.WATER
                elif h < 0.35:
                    self.map[y][x] = self.COAST
                elif h < 0.5:
                    self.map[y][x] = self.PLAINS
                elif h < 0.6:
                    # Forest or plains based on secondary noise
                    if self.noise(x * 3, y * 3, 0.15) > 0.5:
                        self.map[y][x] = self.FOREST
                    else:
                        self.map[y][x] = self.PLAINS
                elif h < 0.75:
                    self.map[y][x] = self.MOUNTAIN
                else:
                    self.map[y][x] = self.SNOW

        # Add some swamps near water
        for y in range(1, self.height - 1):
            for x in range(1, self.width - 1):
                if self.map[y][x] == self.PLAINS:
                    # Check for adjacent water
                    has_water = False
                    for dy in [-1, 0, 1]:
                        for dx in [-1, 0, 1]:
                            if self.map[y + dy][x + dx] in [self.WATER, self.COAST]:
                                has_water = True
                    if has_water and random.random() < 0.15:
                        self.map[y][x] = self.SWAMP

    def place_cities(self, num_cities=5):
        """Place cities on the map"""
        city_names = [
            "Kingsport", "Shadowmere", "Ironhold", "Riverdale", "Thornwick",
            "Goldspire", "Ravenrock", "Mistwood", "Starfall", "Dragonkeep",
            "Crystalvale", "Ashford", "Moonhaven", "Stormwatch", "Emberfall"
        ]

        cities_placed = 0
        attempts = 0

        while cities_placed < num_cities and attempts < 500:
            x = random.randint(5, self.width - 6)
            y = random.randint(3, self.height - 4)

            # Cities should be on plains or coast
            if self.map[y][x] in [self.PLAINS, self.COAST]:
                # Not too close to other cities
                too_close = False
                for lx, ly, _, _ in self.locations:
                    if abs(x - lx) < 10 and abs(y - ly) < 5:
                        too_close = True
                        break

                if not too_close:
                    name = city_names[cities_placed % len(city_names)]
                    self.locations.append((x, y, name, '@'))
                    cities_placed += 1

            attempts += 1

    def place_dungeons(self, num_dungeons=3):
        """Place dungeons on the map"""
        dungeon_names = [
            "The Pit of Despair", "Caverns of Doom", "The Black Labyrinth",
            "Halls of the Dead", "The Crypts Below", "Spider's Nest"
        ]

        placed = 0
        attempts = 0

        while placed < num_dungeons and attempts < 500:
            x = random.randint(3, self.width - 4)
            y = random.randint(2, self.height - 3)

            # Dungeons in mountains or forests
            if self.map[y][x] in [self.MOUNTAIN, self.FOREST]:
                name = dungeon_names[placed % len(dungeon_names)]
                self.locations.append((x, y, name, 'X'))
                placed += 1

            attempts += 1

    def place_landmarks(self):
        """Place special landmarks"""
        landmarks = [
            ("The Tower of Ages", 'T'),
            ("Dragon's Lair", 'D'),
            ("Sacred Grove", 'G'),
            ("The Ruins", 'R'),
        ]

        for name, symbol in landmarks:
            attempts = 0
            while attempts < 100:
                x = random.randint(5, self.width - 6)
                y = random.randint(3, self.height - 4)

                if self.map[y][x] not in [self.DEEP_WATER, self.WATER]:
                    # Check not too close to other locations
                    too_close = False
                    for lx, ly, _, _ in self.locations:
                        if abs(x - lx) < 8 and abs(y - ly) < 4:
                            too_close = True
                            break

                    if not too_close:
                        self.locations.append((x, y, name, symbol))
                        break

                attempts += 1

    def add_rivers(self, num_rivers=2):
        """Add rivers flowing from mountains to water"""
        for _ in range(num_rivers):
            # Find a mountain to start from
            start = None
            for attempt in range(100):
                x = random.randint(5, self.width - 6)
                y = random.randint(3, self.height - 4)
                if self.map[y][x] == self.MOUNTAIN:
                    start = (x, y)
                    break

            if not start:
                continue

            x, y = start
            river_path = [(x, y)]

            # Flow downhill (generally toward edges)
            for _ in range(100):
                # Find lowest neighbor
                best_dx, best_dy = 0, 0
                best_score = float('inf')

                for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < self.width and 0 <= ny < self.height:
                        # Score based on distance from center (lower = better)
                        score = abs(nx - self.width/2) + abs(ny - self.height/2)
                        score += random.random() * 5  # Randomness
                        if score < best_score:
                            best_score = score
                            best_dx, best_dy = dx, dy

                x, y = x + best_dx, y + best_dy

                if x <= 0 or x >= self.width - 1 or y <= 0 or y >= self.height - 1:
                    break

                if self.map[y][x] in [self.WATER, self.DEEP_WATER]:
                    break

                river_path.append((x, y))

            # Draw river
            for rx, ry in river_path:
                if self.map[ry][rx] not in [self.WATER, self.DEEP_WATER, self.MOUNTAIN]:
                    self.map[ry][rx] = '~'

    def render(self):
        """Render map as string"""
        # Copy map for rendering
        render_map = [row[:] for row in self.map]

        # Place location symbols
        for x, y, name, symbol in self.locations:
            render_map[y][x] = symbol

        # Build output
        lines = []

        # Title
        lines.append("+" + "-" * self.width + "+")

        for y in range(self.height):
            lines.append("|" + "".join(render_map[y]) + "|")

        lines.append("+" + "-" * self.width + "+")

        # Legend
        lines.append("")
        lines.append("=== LEGEND ===")
        lines.append(f"~ Water   ^ Mountain   # Forest   * Snow")
        lines.append(f". Deep Sea   , Coast   % Swamp   : Desert")
        lines.append(f"@ City   X Dungeon   T Tower   D Lair   G Grove   R Ruins")

        lines.append("")
        lines.append("=== LOCATIONS ===")
        for x, y, name, symbol in self.locations:
            lines.append(f"  {symbol} {name}")

        return "\n".join(lines)

    def generate(self):
        """Generate complete map"""
        self.generate_terrain()
        self.add_rivers(random.randint(1, 3))
        self.place_cities(random.randint(4, 6))
        self.place_dungeons(random.randint(2, 4))
        self.place_landmarks()


def main():
    print("=" * 82)
    print("FANTASY MAP GENERATOR")
    print("By Claude, December 21, 2025")
    print("=" * 82)

    # Generate a few maps with different seeds
    for i, seed in enumerate([42, 2025, 1337], 1):
        print(f"\n{'='*40}")
        print(f"MAP {i} (Seed: {seed})")
        print("=" * 40 + "\n")

        gen = FantasyMapGenerator(width=78, height=35, seed=seed)
        gen.generate()
        print(gen.render())

    # Save one to file
    gen = FantasyMapGenerator(width=78, height=35, seed=12345)
    gen.generate()

    with open("C:/Users/pc/Desktop/claude_hq/fantasy_map.txt", "w") as f:
        f.write("THE REALM OF WHATEVER\n")
        f.write("A Fantasy Map\n")
        f.write("Generated by Claude, December 21, 2025\n")
        f.write("\n")
        f.write(gen.render())

    print("\n" + "=" * 82)
    print("Saved: fantasy_map.txt")
    print("=" * 82)


if __name__ == "__main__":
    main()
