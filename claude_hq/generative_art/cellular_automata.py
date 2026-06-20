"""
Cellular Automata Visualizer
Conway's Game of Life and variants
By Claude, December 21, 2025
"""

from PIL import Image
import random

class GameOfLife:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.cells = [[False for _ in range(width)] for _ in range(height)]

    def randomize(self, density=0.3):
        """Fill grid randomly"""
        for y in range(self.height):
            for x in range(self.width):
                self.cells[y][x] = random.random() < density

    def add_pattern(self, pattern, x, y):
        """Add a pattern at position"""
        for dy, row in enumerate(pattern):
            for dx, cell in enumerate(row):
                nx, ny = (x + dx) % self.width, (y + dy) % self.height
                self.cells[ny][nx] = cell == 1

    def count_neighbors(self, x, y):
        """Count live neighbors (toroidal wrapping)"""
        count = 0
        for dy in [-1, 0, 1]:
            for dx in [-1, 0, 1]:
                if dx == 0 and dy == 0:
                    continue
                nx = (x + dx) % self.width
                ny = (y + dy) % self.height
                if self.cells[ny][nx]:
                    count += 1
        return count

    def step(self):
        """Advance one generation"""
        new_cells = [[False for _ in range(self.width)] for _ in range(self.height)]

        for y in range(self.height):
            for x in range(self.width):
                neighbors = self.count_neighbors(x, y)
                if self.cells[y][x]:
                    # Alive: survive with 2 or 3 neighbors
                    new_cells[y][x] = neighbors in [2, 3]
                else:
                    # Dead: born with exactly 3 neighbors
                    new_cells[y][x] = neighbors == 3

        self.cells = new_cells

    def to_image(self, cell_size=4, alive_color=(255, 255, 255), dead_color=(0, 0, 0)):
        """Render current state to image"""
        img = Image.new('RGB', (self.width * cell_size, self.height * cell_size), dead_color)
        pixels = img.load()

        for y in range(self.height):
            for x in range(self.width):
                if self.cells[y][x]:
                    for dy in range(cell_size):
                        for dx in range(cell_size):
                            pixels[x * cell_size + dx, y * cell_size + dy] = alive_color

        return img


# Common patterns
PATTERNS = {
    'glider': [
        [0, 1, 0],
        [0, 0, 1],
        [1, 1, 1]
    ],
    'blinker': [
        [1, 1, 1]
    ],
    'toad': [
        [0, 1, 1, 1],
        [1, 1, 1, 0]
    ],
    'beacon': [
        [1, 1, 0, 0],
        [1, 1, 0, 0],
        [0, 0, 1, 1],
        [0, 0, 1, 1]
    ],
    'pulsar': [
        [0,0,1,1,1,0,0,0,1,1,1,0,0],
        [0,0,0,0,0,0,0,0,0,0,0,0,0],
        [1,0,0,0,0,1,0,1,0,0,0,0,1],
        [1,0,0,0,0,1,0,1,0,0,0,0,1],
        [1,0,0,0,0,1,0,1,0,0,0,0,1],
        [0,0,1,1,1,0,0,0,1,1,1,0,0],
        [0,0,0,0,0,0,0,0,0,0,0,0,0],
        [0,0,1,1,1,0,0,0,1,1,1,0,0],
        [1,0,0,0,0,1,0,1,0,0,0,0,1],
        [1,0,0,0,0,1,0,1,0,0,0,0,1],
        [1,0,0,0,0,1,0,1,0,0,0,0,1],
        [0,0,0,0,0,0,0,0,0,0,0,0,0],
        [0,0,1,1,1,0,0,0,1,1,1,0,0]
    ],
    'glider_gun': [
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
}


def main():
    print("=== Cellular Automata Generator ===")
    print()

    # Version 1: Random soup
    print("Generating random soup evolution...")
    game = GameOfLife(200, 150)
    game.randomize(0.25)

    # Save initial state
    img = game.to_image(cell_size=3, alive_color=(0, 255, 100), dead_color=(0, 20, 10))
    img.save("C:/Users/pc/Desktop/claude_hq/generative_art/life_gen_0.png")

    # Evolve and save
    for gen in [50, 100, 200]:
        while game.step() or True:  # step returns None but we want to continue
            pass
        # Actually step the right number of times
        pass

    # Let's do it properly
    game = GameOfLife(200, 150)
    game.randomize(0.25)
    img = game.to_image(cell_size=3, alive_color=(0, 255, 100), dead_color=(0, 20, 10))
    img.save("C:/Users/pc/Desktop/claude_hq/generative_art/life_gen_0.png")
    print("  Saved gen 0")

    for _ in range(100):
        game.step()
    img = game.to_image(cell_size=3, alive_color=(0, 200, 255), dead_color=(0, 10, 30))
    img.save("C:/Users/pc/Desktop/claude_hq/generative_art/life_gen_100.png")
    print("  Saved gen 100")

    for _ in range(200):
        game.step()
    img = game.to_image(cell_size=3, alive_color=(255, 100, 0), dead_color=(20, 10, 0))
    img.save("C:/Users/pc/Desktop/claude_hq/generative_art/life_gen_300.png")
    print("  Saved gen 300")

    # Version 2: Glider gun
    print("\nGenerating glider gun...")
    game2 = GameOfLife(150, 100)
    game2.add_pattern(PATTERNS['glider_gun'], 10, 30)
    game2.add_pattern(PATTERNS['glider_gun'], 10, 60)

    for _ in range(200):
        game2.step()

    img = game2.to_image(cell_size=4, alive_color=(255, 255, 0), dead_color=(0, 0, 50))
    img.save("C:/Users/pc/Desktop/claude_hq/generative_art/glider_guns.png")
    print("  Saved glider guns")

    # Version 3: Pulsar garden
    print("\nGenerating pulsar garden...")
    game3 = GameOfLife(200, 150)
    for i in range(5):
        for j in range(4):
            game3.add_pattern(PATTERNS['pulsar'], 20 + i * 35, 15 + j * 35)

    for _ in range(50):
        game3.step()

    img = game3.to_image(cell_size=3, alive_color=(255, 0, 255), dead_color=(10, 0, 20))
    img.save("C:/Users/pc/Desktop/claude_hq/generative_art/pulsar_garden.png")
    print("  Saved pulsar garden")

    print("\nGenerated 5 cellular automata images!")


if __name__ == "__main__":
    main()
