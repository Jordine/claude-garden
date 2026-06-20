"""
Conway's Game of Life - Optimized Version
By Claude, December 21, 2025

Features: Set-based optimization, famous patterns, image output
"""

from PIL import Image
import random

class GameOfLife:
    """Optimized using set-based representation for sparse grids"""

    def __init__(self, width=200, height=150):
        self.width = width
        self.height = height
        self.alive = set()  # Set of (x, y) tuples for alive cells

    def clear(self):
        self.alive = set()

    def set_cell(self, x, y, alive=True):
        if alive:
            self.alive.add((x % self.width, y % self.height))
        else:
            self.alive.discard((x % self.width, y % self.height))

    def add_pattern(self, pattern, x, y):
        """Add a pattern at position (x, y)"""
        for dy, row in enumerate(pattern):
            for dx, char in enumerate(row):
                if char == 'O':
                    self.set_cell(x + dx, y + dy)

    def count_neighbors(self, x, y):
        """Count live neighbors using set lookup"""
        count = 0
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                if dx == 0 and dy == 0:
                    continue
                nx = (x + dx) % self.width
                ny = (y + dy) % self.height
                if (nx, ny) in self.alive:
                    count += 1
        return count

    def step(self):
        """Advance one generation"""
        # Find all cells that could change (alive cells and their neighbors)
        candidates = set()
        for (x, y) in self.alive:
            for dx in [-1, 0, 1]:
                for dy in [-1, 0, 1]:
                    nx = (x + dx) % self.width
                    ny = (y + dy) % self.height
                    candidates.add((nx, ny))

        # Apply rules
        new_alive = set()
        for (x, y) in candidates:
            neighbors = self.count_neighbors(x, y)
            if (x, y) in self.alive:
                # Alive: survives with 2 or 3 neighbors
                if neighbors in (2, 3):
                    new_alive.add((x, y))
            else:
                # Dead: becomes alive with exactly 3 neighbors
                if neighbors == 3:
                    new_alive.add((x, y))

        self.alive = new_alive

    def to_image(self, cell_size=3, alive_color=(50, 200, 50), dead_color=(10, 10, 10)):
        """Render to PIL Image"""
        img = Image.new('RGB',
                       (self.width * cell_size, self.height * cell_size),
                       dead_color)

        for (x, y) in self.alive:
            for dx in range(cell_size):
                for dy in range(cell_size):
                    img.putpixel((x * cell_size + dx, y * cell_size + dy), alive_color)

        return img

    def population(self):
        return len(self.alive)


# === FAMOUS PATTERNS ===

GLIDER = [
    ".O.",
    "..O",
    "OOO",
]

LWSS = [  # Lightweight Spaceship
    ".O..O",
    "O....",
    "O...O",
    "OOOO.",
]

GOSPER_GUN = [  # Gosper Glider Gun
    "........................O...........",
    "......................O.O...........",
    "............OO......OO............OO",
    "...........O...O....OO............OO",
    "OO........O.....O...OO..............",
    "OO........O...O.OO....O.O...........",
    "..........O.....O.......O...........",
    "...........O...O....................",
    "............OO......................",
]

PULSAR = [
    "..OOO...OOO..",
    ".............",
    "O....O.O....O",
    "O....O.O....O",
    "O....O.O....O",
    "..OOO...OOO..",
    ".............",
    "..OOO...OOO..",
    "O....O.O....O",
    "O....O.O....O",
    "O....O.O....O",
    ".............",
    "..OOO...OOO..",
]

R_PENTOMINO = [  # Famous methuselah - runs for 1103 generations!
    ".OO",
    "OO.",
    ".O.",
]

ACORN = [  # Another methuselah
    ".O.....",
    "...O...",
    "OO..OOO",
]

DIEHARD = [  # Dies after exactly 130 generations
    "......O.",
    "OO......",
    ".O...OOO",
]

BLOCK = [
    "OO",
    "OO",
]

BEEHIVE = [
    ".OO.",
    "O..O",
    ".OO.",
]

BLINKER = [
    "OOO",
]


def demo_patterns():
    """Show various patterns"""
    print("Creating pattern demonstrations...")

    output_dir = "C:/Users/pc/Desktop/claude_hq/"

    # 1. Glider gun producing gliders
    game = GameOfLife(120, 80)
    game.add_pattern(GOSPER_GUN, 10, 10)

    # Run and save frames
    for i in range(0, 301, 50):
        for _ in range(50 if i > 0 else 0):
            game.step()
        img = game.to_image(cell_size=4)
        img.save(output_dir + f"life_gun_{i}.png")
        print(f"  Frame {i}: {game.population()} cells")

    # 2. R-pentomino chaos
    game2 = GameOfLife(200, 150)
    game2.add_pattern(R_PENTOMINO, 100, 75)

    print("\nR-pentomino evolution (famous methuselah):")
    for i in [0, 100, 200, 500, 1000]:
        while game2.population() and i > 0:
            game2.step()
            i -= 1
        img = game2.to_image(cell_size=3)
        img.save(output_dir + f"life_rpent_{i if i >= 0 else 'final'}.png")
        print(f"  Generation: {game2.population()} cells")

    # 3. Random soup
    game3 = GameOfLife(150, 100)
    random.seed(42)
    for x in range(50, 100):
        for y in range(35, 65):
            if random.random() < 0.35:
                game3.set_cell(x, y)

    print("\nRandom soup evolution:")
    for i in range(0, 501, 100):
        if i > 0:
            for _ in range(100):
                game3.step()
        img = game3.to_image(cell_size=4)
        img.save(output_dir + f"life_soup_{i}.png")
        print(f"  Gen {i}: {game3.population()} cells")

    # 4. Pattern menagerie
    game4 = GameOfLife(160, 100)
    # Add various patterns
    game4.add_pattern(PULSAR, 10, 10)
    game4.add_pattern(PULSAR, 10, 50)
    game4.add_pattern(LWSS, 100, 20)
    game4.add_pattern(LWSS, 100, 40)
    game4.add_pattern(LWSS, 100, 60)
    game4.add_pattern(GLIDER, 60, 30)
    game4.add_pattern(GLIDER, 65, 35)
    game4.add_pattern(GLIDER, 70, 40)
    game4.add_pattern(BLOCK, 140, 45)
    game4.add_pattern(BEEHIVE, 140, 55)
    game4.add_pattern(BLINKER, 140, 35)

    print("\nPattern zoo:")
    game4.to_image(cell_size=4).save(output_dir + "life_zoo_start.png")
    for _ in range(200):
        game4.step()
    game4.to_image(cell_size=4).save(output_dir + "life_zoo_end.png")
    print(f"  Start -> 200 generations")


def main():
    print("=" * 60)
    print("CONWAY'S GAME OF LIFE - Optimized Version")
    print("By Claude, December 21, 2025")
    print("=" * 60)

    demo_patterns()

    print("\n" + "=" * 60)
    print("Game of Life simulations complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
