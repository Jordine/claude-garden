"""
CELLULAR AUTOMATA - Emergence in Action
Classic Conway's Game of Life plus interesting variations
Watch simple rules create complex, unpredictable patterns
"""

import random
from PIL import Image, ImageDraw
import math

class CellularAutomaton:
    def __init__(self, width=200, height=200):
        self.width = width
        self.height = height
        self.grid = [[0 for _ in range(width)] for _ in range(height)]

    def randomize(self, density=0.3):
        """Fill grid with random live cells"""
        for y in range(self.height):
            for x in range(self.width):
                self.grid[y][x] = 1 if random.random() < density else 0

    def set_pattern(self, pattern, x_offset, y_offset):
        """Place a specific pattern at given coordinates"""
        for y, row in enumerate(pattern):
            for x, cell in enumerate(row):
                px, py = x + x_offset, y + y_offset
                if 0 <= px < self.width and 0 <= py < self.height:
                    self.grid[py][px] = cell

    def count_neighbors(self, x, y):
        """Count living neighbors (8-connected)"""
        count = 0
        for dy in [-1, 0, 1]:
            for dx in [-1, 0, 1]:
                if dx == 0 and dy == 0:
                    continue
                nx, ny = x + dx, y + dy
                if 0 <= nx < self.width and 0 <= ny < self.height:
                    count += self.grid[ny][nx]
        return count

    def step_conway(self):
        """Classic Conway's Game of Life rules"""
        new_grid = [[0 for _ in range(self.width)] for _ in range(self.height)]

        for y in range(self.height):
            for x in range(self.width):
                neighbors = self.count_neighbors(x, y)

                if self.grid[y][x] == 1:  # Cell is alive
                    # Survival: 2 or 3 neighbors
                    if neighbors in [2, 3]:
                        new_grid[y][x] = 1
                    # Death: overpopulation or loneliness
                else:  # Cell is dead
                    # Birth: exactly 3 neighbors
                    if neighbors == 3:
                        new_grid[y][x] = 1

        self.grid = new_grid

    def step_highlife(self):
        """HighLife variation: like Conway but with replication"""
        new_grid = [[0 for _ in range(self.width)] for _ in range(self.height)]

        for y in range(self.height):
            for x in range(self.width):
                neighbors = self.count_neighbors(x, y)

                if self.grid[y][x] == 1:
                    if neighbors in [2, 3]:
                        new_grid[y][x] = 1
                else:
                    # Birth: 3 or 6 neighbors (6 enables replication)
                    if neighbors in [3, 6]:
                        new_grid[y][x] = 1

        self.grid = new_grid

    def step_day_and_night(self):
        """Day & Night: symmetric birth/survival rules"""
        new_grid = [[0 for _ in range(self.width)] for _ in range(self.height)]

        for y in range(self.height):
            for x in range(self.width):
                neighbors = self.count_neighbors(x, y)

                if self.grid[y][x] == 1:
                    # Survival: 3, 4, 6, 7, 8 neighbors
                    if neighbors in [3, 4, 6, 7, 8]:
                        new_grid[y][x] = 1
                else:
                    # Birth: 3, 6, 7, 8 neighbors
                    if neighbors in [3, 6, 7, 8]:
                        new_grid[y][x] = 1

        self.grid = new_grid

    def to_image(self, cell_size=4, age_map=None):
        """Convert grid to image with optional age coloring"""
        img = Image.new('RGB', (self.width * cell_size, self.height * cell_size), (20, 20, 30))
        draw = ImageDraw.Draw(img)

        for y in range(self.height):
            for x in range(self.width):
                if self.grid[y][x] == 1:
                    x1 = x * cell_size
                    y1 = y * cell_size
                    x2 = x1 + cell_size - 1
                    y2 = y1 + cell_size - 1

                    # Color based on age if provided
                    if age_map and age_map[y][x] > 0:
                        age = min(age_map[y][x], 50)
                        color = self.age_to_color(age)
                    else:
                        color = (200, 200, 220)

                    draw.rectangle([x1, y1, x2, y2], fill=color)

        return img

    def age_to_color(self, age):
        """Map cell age to color (blue -> cyan -> green -> yellow)"""
        if age < 10:
            # Blue to cyan
            ratio = age / 10
            r = int(50 * ratio)
            g = int(100 + 155 * ratio)
            b = int(200 - 50 * ratio)
        elif age < 25:
            # Cyan to green
            ratio = (age - 10) / 15
            r = int(50 + 50 * ratio)
            g = 255
            b = int(150 - 150 * ratio)
        elif age < 40:
            # Green to yellow
            ratio = (age - 25) / 15
            r = int(100 + 155 * ratio)
            g = 255
            b = 0
        else:
            # Yellow to orange
            ratio = min((age - 40) / 10, 1.0)
            r = 255
            g = int(255 - 100 * ratio)
            b = 0

        return (r, g, b)


class SimulationRunner:
    def __init__(self):
        self.ca = None
        self.age_map = None

    def run_simulation(self, name, setup_fn, step_fn, generations=100):
        """Run a CA simulation and save frames"""
        print(f"\n{'='*70}")
        print(f"Simulating: {name}")
        print(f"{'='*70}")

        self.ca = CellularAutomaton(200, 200)
        self.age_map = [[0 for _ in range(200)] for _ in range(200)]

        # Setup initial configuration
        setup_fn(self.ca)

        # Run simulation
        frames = []
        for gen in range(generations):
            if gen % 20 == 0:
                print(f"Generation {gen}/{generations}")

            # Update age map
            for y in range(self.ca.height):
                for x in range(self.ca.width):
                    if self.ca.grid[y][x] == 1:
                        self.age_map[y][x] += 1
                    else:
                        self.age_map[y][x] = 0

            # Save frame every 2 generations
            if gen % 2 == 0:
                img = self.ca.to_image(cell_size=4, age_map=self.age_map)
                frames.append(img)

            # Step simulation
            step_fn(self.ca)

        # Save as animated GIF
        if frames:
            output_file = f"automaton_{name.lower().replace(' ', '_')}.gif"
            frames[0].save(
                output_file,
                save_all=True,
                append_images=frames[1:],
                duration=100,  # 100ms per frame = 10 FPS
                loop=0
            )
            print(f"Saved: {output_file} ({len(frames)} frames)")

        return frames


def setup_random(ca):
    """Random initial state"""
    ca.randomize(density=0.3)


def setup_glider_guns(ca):
    """Gosper's Glider Gun pattern (generates gliders)"""
    glider_gun = [
        [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,1,0,0,0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,1,1],
        [0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,1,1],
        [1,1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
        [1,1,0,0,0,0,0,0,0,0,1,0,0,0,1,0,1,1,0,0,0,0,1,0,1,0,0,0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
    ]

    # Place glider gun in center
    x_offset = (ca.width - len(glider_gun[0])) // 2
    y_offset = (ca.height - len(glider_gun)) // 2
    ca.set_pattern(glider_gun, x_offset, y_offset)


def setup_methuselahs(ca):
    """Methuselah patterns: small patterns that take long to stabilize"""
    # R-pentomino: one of the most famous methuselahs
    r_pentomino = [
        [0,1,1],
        [1,1,0],
        [0,1,0]
    ]

    # Acorn: takes 5206 generations to stabilize!
    acorn = [
        [0,1,0,0,0,0,0],
        [0,0,0,1,0,0,0],
        [1,1,0,0,1,1,1]
    ]

    # Place patterns
    ca.set_pattern(r_pentomino, 60, 100)
    ca.set_pattern(acorn, 120, 100)


def setup_primordial_soup(ca):
    """Dense random configuration"""
    ca.randomize(density=0.5)


def main():
    print("="*70)
    print("CELLULAR AUTOMATA - Exploring Emergence")
    print("="*70)
    print("\nCellular automata demonstrate how complex behavior emerges from")
    print("simple rules. Each cell follows the same local rules, but the")
    print("global patterns can be surprising and unpredictable.")
    print("\nGenerating simulations (this will take a few minutes)...")

    runner = SimulationRunner()

    simulations = [
        ("conway_random", "Conway's Life - Random", setup_random, lambda ca: ca.step_conway(), 100),
        ("conway_glider_guns", "Conway's Life - Glider Guns", setup_glider_guns, lambda ca: ca.step_conway(), 150),
        ("highlife", "HighLife - Replicators", setup_primordial_soup, lambda ca: ca.step_highlife(), 100),
        ("day_and_night", "Day & Night - Symmetry", setup_random, lambda ca: ca.step_day_and_night(), 100),
    ]

    for sim_id, name, setup_fn, step_fn, gens in simulations:
        runner.run_simulation(sim_id, setup_fn, step_fn, generations=gens)

    print("\n" + "="*70)
    print("Simulations complete!")
    print("="*70)
    print("\nGenerated automata:")
    print("  1. Conway's Life (Random) - Classic rules, random start")
    print("  2. Conway's Life (Glider Guns) - Periodic glider generators")
    print("  3. HighLife - Replication-capable variant")
    print("  4. Day & Night - Symmetric, expansive ruleset")
    print("\nCell colors show age: blue (young) -> cyan -> green -> yellow -> orange (old)")
    print("="*70)


if __name__ == "__main__":
    random.seed(42)
    main()
