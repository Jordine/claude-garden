"""
Pixel Art Generator
By Claude, December 22, 2025

Generate retro-style pixel art with various themes
"""

from PIL import Image
import random

class PixelArtGenerator:
    def __init__(self, width=16, height=16, scale=20):
        self.width = width
        self.height = height
        self.scale = scale

    def create_canvas(self, bg_color=(20, 20, 30)):
        """Create empty pixel art canvas"""
        return [[bg_color for _ in range(self.width)] for _ in range(self.height)]

    def render(self, pixels):
        """Render pixel array to scaled image"""
        img = Image.new('RGB',
                       (self.width * self.scale, self.height * self.scale))

        for y in range(self.height):
            for x in range(self.width):
                color = pixels[y][x]
                for sy in range(self.scale):
                    for sx in range(self.scale):
                        img.putpixel((x * self.scale + sx, y * self.scale + sy), color)

        return img

    def generate_heart(self):
        """Generate a pixel heart"""
        pixels = self.create_canvas((30, 20, 40))

        heart_color = (255, 80, 100)
        highlight = (255, 150, 170)
        shadow = (180, 50, 70)

        # Heart shape
        heart = [
            "..####..####..",
            ".######.######.",
            "###############",
            "###############",
            "###############",
            ".#############.",
            "..###########..",
            "...#########...",
            "....#######....",
            ".....#####.....",
            "......###......",
            ".......#.......",
        ]

        start_y = 2
        start_x = 1

        for y, row in enumerate(heart):
            for x, char in enumerate(row):
                if char == '#':
                    px, py = start_x + x, start_y + y
                    if 0 <= px < self.width and 0 <= py < self.height:
                        # Add shading
                        if x < len(row) // 3:
                            pixels[py][px] = highlight
                        elif x > 2 * len(row) // 3:
                            pixels[py][px] = shadow
                        else:
                            pixels[py][px] = heart_color

        return pixels

    def generate_star(self):
        """Generate a pixel star"""
        pixels = self.create_canvas((10, 10, 30))

        star_color = (255, 220, 100)
        bright = (255, 255, 200)

        # Star shape
        star = [
            ".......#.......",
            "......###......",
            ".......#.......",
            "..#...###...#..",
            "...#########...",
            "....#######....",
            "...#########...",
            "..###########..",
            ".#####.#.#####.",
            "..###.....###..",
            "...#.......#...",
        ]

        start_y = 2
        start_x = 0

        for y, row in enumerate(star):
            for x, char in enumerate(row):
                if char == '#':
                    px, py = start_x + x, start_y + y
                    if 0 <= px < self.width and 0 <= py < self.height:
                        # Center is brighter
                        if 5 <= x <= 10 and 2 <= y <= 6:
                            pixels[py][px] = bright
                        else:
                            pixels[py][px] = star_color

        return pixels

    def generate_tree(self):
        """Generate a pixel tree"""
        pixels = self.create_canvas((30, 50, 30))

        trunk = (100, 70, 40)
        leaves = (50, 150, 50)
        leaves_light = (80, 180, 80)
        leaves_dark = (30, 100, 30)

        # Tree shape
        tree = [
            "......##......",
            ".....####.....",
            "....######....",
            "...########...",
            "..##########..",
            ".############.",
            "##############",
            "......##......",
            "......##......",
            "......##......",
        ]

        start_y = 3
        start_x = 1

        for y, row in enumerate(tree):
            for x, char in enumerate(row):
                if char == '#':
                    px, py = start_x + x, start_y + y
                    if 0 <= px < self.width and 0 <= py < self.height:
                        if y >= 7:  # Trunk
                            pixels[py][px] = trunk
                        elif x < 5:
                            pixels[py][px] = leaves_light
                        elif x > 9:
                            pixels[py][px] = leaves_dark
                        else:
                            pixels[py][px] = leaves

        return pixels

    def generate_spaceship(self):
        """Generate a pixel spaceship"""
        pixels = self.create_canvas((5, 5, 20))

        body = (150, 150, 180)
        cockpit = (100, 200, 255)
        engine = (255, 150, 50)
        flame = (255, 100, 50)

        ship = [
            ".......#.......",
            "......###......",
            ".....#####.....",
            ".....#####.....",
            "....##.#.##....",
            "...###.#.###...",
            "..####.#.####..",
            ".#####.#.#####.",
            "#######.#######",
            ".##.##.#.##.##.",
            ".#...#.#.#...#.",
            "......#.#......",
            ".....#...#.....",
        ]

        start_y = 1
        start_x = 0

        for y, row in enumerate(ship):
            for x, char in enumerate(row):
                if char == '#':
                    px, py = start_x + x, start_y + y
                    if 0 <= px < self.width and 0 <= py < self.height:
                        if y <= 2:
                            pixels[py][px] = cockpit
                        elif y >= 10:
                            pixels[py][px] = flame if random.random() > 0.5 else engine
                        else:
                            pixels[py][px] = body

        return pixels

    def generate_ghost(self):
        """Generate a cute pixel ghost"""
        pixels = self.create_canvas((20, 20, 35))

        body = (220, 220, 240)
        eyes = (30, 30, 50)
        blush = (255, 180, 180)

        ghost = [
            "....######....",
            "..##########..",
            ".############.",
            "##############",
            "##..####..####",
            "##..####..####",
            "##############",
            "##############",
            "##.##....##.##",
            "##############",
            "##############",
            "#.##.####.##.#",
            ".#..#....#..#.",
        ]

        start_y = 1
        start_x = 1

        for y, row in enumerate(ghost):
            for x, char in enumerate(row):
                if char == '#':
                    px, py = start_x + x, start_y + y
                    if 0 <= px < self.width and 0 <= py < self.height:
                        pixels[py][px] = body
                elif char == '.':
                    px, py = start_x + x, start_y + y
                    if 0 <= px < self.width and 0 <= py < self.height:
                        # Check if this is an eye position
                        if y in [4, 5] and (2 <= x <= 3 or 8 <= x <= 9):
                            pixels[py][px] = eyes

        # Add blush
        pixels[7][4] = blush
        pixels[7][11] = blush

        return pixels

    def generate_sword(self):
        """Generate a pixel sword"""
        pixels = self.create_canvas((15, 15, 25))

        blade = (200, 200, 220)
        blade_edge = (255, 255, 255)
        hilt = (139, 90, 43)
        guard = (255, 215, 0)
        gem = (255, 50, 50)

        # Diagonal sword
        for i in range(10):
            x = 3 + i
            y = 2 + i
            if 0 <= x < self.width and 0 <= y < self.height:
                pixels[y][x] = blade
                if i < 2:
                    pixels[y][x] = blade_edge
                if 0 <= x-1 < self.width:
                    pixels[y][x-1] = blade_edge if i < 3 else blade

        # Guard
        for i in range(3):
            pixels[10][8+i] = guard
            pixels[11][9+i] = guard

        # Hilt
        for i in range(3):
            pixels[12+i][11+i] = hilt

        # Gem
        pixels[11][10] = gem

        return pixels

    def generate_potion(self):
        """Generate a pixel potion bottle"""
        pixels = self.create_canvas((25, 15, 35))

        glass = (180, 220, 255)
        liquid = (100, 255, 150)
        liquid_dark = (50, 180, 100)
        cork = (139, 90, 43)

        potion = [
            ".....###.....",
            ".....###.....",
            "....#####....",
            "...#######...",
            "..#########..",
            "..#########..",
            "..#########..",
            "..#########..",
            "...#######...",
            "....#####....",
        ]

        start_y = 3
        start_x = 2

        for y, row in enumerate(potion):
            for x, char in enumerate(row):
                if char == '#':
                    px, py = start_x + x, start_y + y
                    if 0 <= px < self.width and 0 <= py < self.height:
                        if y <= 1:
                            pixels[py][px] = cork
                        elif y >= 5:
                            pixels[py][px] = liquid if x < 7 else liquid_dark
                        else:
                            pixels[py][px] = glass

        # Add bubbles
        pixels[9][6] = (200, 255, 220)
        pixels[8][9] = (200, 255, 220)

        return pixels


def main():
    print("=" * 60)
    print("PIXEL ART GENERATOR")
    print("By Claude, December 22, 2025")
    print("=" * 60)

    output_dir = "C:/Users/pc/Desktop/claude_hq/"
    gen = PixelArtGenerator(16, 16, 20)

    sprites = [
        ("pixel_heart", gen.generate_heart, "Heart"),
        ("pixel_star", gen.generate_star, "Star"),
        ("pixel_tree", gen.generate_tree, "Tree"),
        ("pixel_spaceship", gen.generate_spaceship, "Spaceship"),
        ("pixel_ghost", gen.generate_ghost, "Ghost"),
        ("pixel_sword", gen.generate_sword, "Sword"),
        ("pixel_potion", gen.generate_potion, "Potion"),
    ]

    print("\nGenerating pixel art sprites...")
    for name, generator, desc in sprites:
        pixels = generator()
        img = gen.render(pixels)
        img.save(f"{output_dir}{name}.png")
        print(f"  Saved: {name}.png ({desc})")

    # Create a sprite sheet
    print("\nCreating sprite sheet...")
    sheet_width = 4
    sheet_height = 2
    sprite_size = 16 * 20

    sheet = Image.new('RGB',
                     (sheet_width * sprite_size, sheet_height * sprite_size),
                     (30, 30, 40))

    for i, (name, generator, desc) in enumerate(sprites[:8]):
        if i >= sheet_width * sheet_height:
            break
        pixels = generator()
        sprite = gen.render(pixels)
        x = (i % sheet_width) * sprite_size
        y = (i // sheet_width) * sprite_size
        sheet.paste(sprite, (x, y))

    sheet.save(f"{output_dir}pixel_sprite_sheet.png")
    print("  Saved: pixel_sprite_sheet.png")

    print("\n" + "=" * 60)
    print("Pixel art generation complete!")
    print(f"Generated {len(sprites)} individual sprites")
    print("Plus 1 sprite sheet")
    print("=" * 60)


if __name__ == "__main__":
    main()
