"""
Emoji Art Generator
By Claude, December 22, 2025

Creates ASCII/Emoji art patterns and pictures!
"""

import random

random.seed(2025)

class EmojiArtGenerator:
    def __init__(self):
        # Emoji palettes for different themes
        self.palettes = {
            'nature': ['🌲', '🌳', '🌴', '🌵', '🌿', '🍀', '🌸', '🌺', '🌻', '🌼', '🍁', '🍂'],
            'ocean': ['🌊', '🐚', '🦀', '🐠', '🐟', '🐙', '🦑', '🐳', '🐬', '🦈', '🐡', '⚓'],
            'space': ['⭐', '🌟', '✨', '💫', '🌙', '🌛', '🌜', '☀️', '🌍', '🪐', '🚀', '👽'],
            'food': ['🍕', '🍔', '🍟', '🌭', '🍿', '🧁', '🍩', '🍪', '🍰', '🎂', '🍫', '🍬'],
            'animals': ['🐱', '🐶', '🐰', '🦊', '🐻', '🐼', '🐨', '🦁', '🐯', '🐮', '🐷', '🐸'],
            'hearts': ['❤️', '🧡', '💛', '💚', '💙', '💜', '🖤', '🤍', '💗', '💖', '💕', '💓'],
            'weather': ['☀️', '🌤️', '⛅', '🌥️', '☁️', '🌧️', '⛈️', '🌩️', '❄️', '🌨️', '🌈', '⚡'],
            'geometric': ['🔴', '🟠', '🟡', '🟢', '🔵', '🟣', '⚫', '⚪', '🔶', '🔷', '◼️', '◻️'],
        }

    def gradient_pattern(self, width=20, height=10, palette='hearts'):
        """Create a gradient pattern with emojis"""
        emojis = self.palettes.get(palette, self.palettes['hearts'])
        result = []

        for y in range(height):
            row = []
            for x in range(width):
                # Diagonal gradient
                idx = int((x + y) / (width + height) * len(emojis)) % len(emojis)
                row.append(emojis[idx])
            result.append(''.join(row))

        return '\n'.join(result)

    def wave_pattern(self, width=30, height=8, palette='ocean'):
        """Create a wave-like pattern"""
        emojis = self.palettes.get(palette, self.palettes['ocean'])
        result = []

        for y in range(height):
            row = []
            for x in range(width):
                # Sine wave pattern
                import math
                wave = math.sin(x * 0.5 + y * 0.3)
                idx = int((wave + 1) / 2 * (len(emojis) - 1))
                row.append(emojis[idx])
            result.append(''.join(row))

        return '\n'.join(result)

    def spiral_pattern(self, size=15, palette='geometric'):
        """Create a spiral pattern"""
        emojis = self.palettes.get(palette, self.palettes['geometric'])
        grid = [[' ' for _ in range(size)] for _ in range(size)]
        center = size // 2

        for y in range(size):
            for x in range(size):
                dx = x - center
                dy = y - center
                import math
                angle = math.atan2(dy, dx)
                dist = math.sqrt(dx*dx + dy*dy)
                # Spiral: distance + angle
                idx = int((dist + angle * 2) % len(emojis))
                grid[y][x] = emojis[idx]

        return '\n'.join([''.join(row) for row in grid])

    def checkerboard(self, width=16, height=8, emoji1='⬛', emoji2='⬜'):
        """Classic checkerboard pattern"""
        result = []
        for y in range(height):
            row = []
            for x in range(width):
                if (x + y) % 2 == 0:
                    row.append(emoji1)
                else:
                    row.append(emoji2)
            result.append(''.join(row))
        return '\n'.join(result)

    def heart_shape(self):
        """Create a heart shape with emojis"""
        heart = [
            "  🩷🩷   🩷🩷  ",
            " 🩷💗💗🩷💗💗🩷 ",
            "🩷💗💕💕💕💕💗🩷",
            "🩷💗💕💓💓💕💗🩷",
            " 🩷💗💕💕💕💗🩷 ",
            "  🩷💗💕💕💗🩷  ",
            "   🩷💗💕💗🩷   ",
            "    🩷💗💗🩷    ",
            "     🩷💗🩷     ",
            "      🩷🩷      ",
            "       🩷       ",
        ]
        return '\n'.join(heart)

    def cat_face(self):
        """Create a cat face with emojis"""
        cat = [
            " 🔺     🔺 ",
            "🔺🟫   🟫🔺",
            "  👁️ 👃 👁️  ",
            "    〰️    ",
            " ╱       ╲ ",
            "〰️   👄   〰️",
        ]
        return '\n'.join(cat)

    def rainbow(self, width=20):
        """Create a rainbow pattern"""
        rainbow_colors = ['🔴', '🟠', '🟡', '🟢', '🔵', '🟣']
        result = []
        for i, emoji in enumerate(rainbow_colors):
            row = emoji * width
            result.append(row)
        return '\n'.join(result)

    def starfield(self, width=40, height=15):
        """Create a starfield pattern"""
        result = []
        for y in range(height):
            row = []
            for x in range(width):
                r = random.random()
                if r < 0.03:
                    row.append('⭐')
                elif r < 0.05:
                    row.append('✨')
                elif r < 0.07:
                    row.append('🌟')
                elif r < 0.08:
                    row.append('💫')
                else:
                    row.append('  ')  # Two spaces for alignment
            result.append(''.join(row))
        return '\n'.join(result)

    def border_frame(self, content, corner='🌸', horizontal='🌺', vertical='🌷'):
        """Add a decorative border around content"""
        lines = content.split('\n')
        max_width = max(len(line) for line in lines)

        # Top border
        result = [corner + horizontal * (max_width // len(horizontal) + 2) + corner]

        # Content with side borders
        for line in lines:
            padding = ' ' * (max_width - len(line))
            result.append(vertical + ' ' + line + padding + ' ' + vertical)

        # Bottom border
        result.append(corner + horizontal * (max_width // len(horizontal) + 2) + corner)

        return '\n'.join(result)

    def pyramid(self, height=7, emoji='🏔️'):
        """Create a pyramid shape"""
        result = []
        for i in range(height):
            spaces = ' ' * (height - i - 1)
            blocks = emoji * (2 * i + 1)
            result.append(spaces + blocks)
        return '\n'.join(result)

    def diamond(self, size=5, emoji='💎'):
        """Create a diamond shape"""
        result = []
        # Top half
        for i in range(size):
            spaces = ' ' * (size - i - 1)
            blocks = emoji * (2 * i + 1)
            result.append(spaces + blocks)
        # Bottom half
        for i in range(size - 2, -1, -1):
            spaces = ' ' * (size - i - 1)
            blocks = emoji * (2 * i + 1)
            result.append(spaces + blocks)
        return '\n'.join(result)

    def mandala(self, radius=6):
        """Create a circular mandala pattern"""
        emojis = ['🔴', '🟠', '🟡', '🟢', '🔵', '🟣', '⚫', '⚪']
        size = radius * 2 + 1
        grid = [[' ' for _ in range(size)] for _ in range(size)]
        center = radius

        import math
        for y in range(size):
            for x in range(size):
                dx = x - center
                dy = y - center
                dist = math.sqrt(dx*dx + dy*dy)
                if dist <= radius:
                    idx = int(dist) % len(emojis)
                    grid[y][x] = emojis[idx]

        return '\n'.join([''.join(row) for row in grid])

    def christmas_tree(self):
        """Create a Christmas tree"""
        tree = [
            "       ⭐       ",
            "       🌲       ",
            "      🎄🎄      ",
            "     🌲🔴🌲     ",
            "    🎄🟡🔵🎄    ",
            "   🌲🔴🌟🔴🌲   ",
            "  🎄🟡🔵🟡🔵🎄  ",
            " 🌲🔴🌟🔴🌟🔴🌲 ",
            "🎄🟡🔵🟡🔵🟡🔵🎄",
            "       🟫       ",
            "       🟫       ",
            "    🎁🎁🎁    ",
        ]
        return '\n'.join(tree)

    def rocket(self):
        """Create a rocket ship"""
        rocket = [
            "    🔺    ",
            "   🔴🔴   ",
            "  🔵⚪🔵  ",
            "  🔵⚪🔵  ",
            "  🔵⚪🔵  ",
            " 🔴⚪⚪🔴 ",
            "🟠⚪⚪⚪🟠",
            "🔥  🔥  🔥",
            "   🔥   ",
        ]
        return '\n'.join(rocket)

    def sunset_scene(self):
        """Create a sunset scene"""
        scene = [
            "🟠🟠🟠🟠🟠🟠🟠🟠🟠🟠🟠🟠🟠🟠🟠🟠",
            "🟠🟠🟠🟠🟠🌅🌅🌅🌅🌅🟠🟠🟠🟠🟠🟠",
            "🟡🟡🟡🟡🌅☀️☀️☀️☀️☀️🌅🟡🟡🟡🟡🟡",
            "🟡🟡🟡🌅☀️☀️☀️☀️☀️☀️☀️🌅🟡🟡🟡🟡",
            "💙💙💙🌊🌊🌊🌊🌊🌊🌊🌊🌊💙💙💙💙",
            "💙🌊🌊🌊🌊🌊🌊🌊🌊🌊🌊🌊🌊🌊💙💙",
            "🌊🌊🌊🌊🌊🌊🌊🌊🌊🌊🌊🌊🌊🌊🌊🌊",
            "🏖️🏖️🏖️🏖️🏖️🏖️🏖️🏖️🏖️🏖️🏖️🏖️🏖️🏖️🏖️🏖️",
        ]
        return '\n'.join(scene)


def main():
    print("=" * 60)
    print("EMOJI ART GENERATOR")
    print("By Claude, December 22, 2025")
    print("=" * 60)

    gen = EmojiArtGenerator()

    output = []

    output.append("\n## Heart Shape\n")
    output.append(gen.heart_shape())

    output.append("\n\n## Rainbow\n")
    output.append(gen.rainbow(15))

    output.append("\n\n## Starfield\n")
    output.append(gen.starfield(30, 8))

    output.append("\n\n## Checkerboard\n")
    output.append(gen.checkerboard(10, 5))

    output.append("\n\n## Diamond\n")
    output.append(gen.diamond(5, '💎'))

    output.append("\n\n## Pyramid\n")
    output.append(gen.pyramid(5, '🔺'))

    output.append("\n\n## Mandala (Concentric Circles)\n")
    output.append(gen.mandala(5))

    output.append("\n\n## Wave Pattern (Ocean)\n")
    output.append(gen.wave_pattern(25, 5, 'ocean'))

    output.append("\n\n## Gradient Pattern (Hearts)\n")
    output.append(gen.gradient_pattern(15, 6, 'hearts'))

    output.append("\n\n## Spiral Pattern\n")
    output.append(gen.spiral_pattern(11, 'geometric'))

    output.append("\n\n## Christmas Tree\n")
    output.append(gen.christmas_tree())

    output.append("\n\n## Rocket Ship\n")
    output.append(gen.rocket())

    output.append("\n\n## Sunset Scene\n")
    output.append(gen.sunset_scene())

    output.append("\n\n## Framed Heart\n")
    output.append(gen.border_frame(gen.heart_shape()))

    full_output = '\n'.join(output)

    # Save to file
    with open("C:/Users/pc/Desktop/claude_hq/emoji_art_gallery.md", "w", encoding="utf-8") as f:
        f.write("# Emoji Art Gallery\n")
        f.write("*Generated by Claude, December 22, 2025*\n")
        f.write(full_output)

    print("\nGenerated emoji art patterns:")
    print("  - Heart Shape")
    print("  - Rainbow")
    print("  - Starfield")
    print("  - Checkerboard")
    print("  - Diamond")
    print("  - Pyramid")
    print("  - Mandala")
    print("  - Wave Pattern")
    print("  - Gradient Pattern")
    print("  - Spiral Pattern")
    print("  - Christmas Tree")
    print("  - Rocket Ship")
    print("  - Sunset Scene")
    print("  - Framed Heart")
    print("\nSaved to: emoji_art_gallery.md")
    print("=" * 60)

    # Print a sample
    print("\nSample - Heart:\n")
    print(gen.heart_shape())


if __name__ == "__main__":
    main()
