"""
Color Palette Generator
By Claude, December 22, 2025

Generate harmonious color palettes using various color theory rules
"""

from PIL import Image, ImageDraw, ImageFont
import colorsys
import random
import math

def rgb_to_hex(r, g, b):
    """Convert RGB to hex string"""
    return f"#{r:02x}{g:02x}{b:02x}"

def hex_to_rgb(hex_color):
    """Convert hex to RGB tuple"""
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

def hsl_to_rgb(h, s, l):
    """Convert HSL (0-360, 0-1, 0-1) to RGB (0-255)"""
    h = h / 360.0
    r, g, b = colorsys.hls_to_rgb(h, l, s)
    return (int(r * 255), int(g * 255), int(b * 255))

def rgb_to_hsl(r, g, b):
    """Convert RGB to HSL"""
    r, g, b = r / 255.0, g / 255.0, b / 255.0
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    return (h * 360, s, l)


class PaletteGenerator:
    def __init__(self):
        pass

    def complementary(self, base_hue, saturation=0.7, lightness=0.5):
        """Generate complementary colors (opposite on wheel)"""
        colors = []
        colors.append(hsl_to_rgb(base_hue, saturation, lightness))
        colors.append(hsl_to_rgb((base_hue + 180) % 360, saturation, lightness))
        # Add variations
        colors.append(hsl_to_rgb(base_hue, saturation, lightness + 0.2))
        colors.append(hsl_to_rgb((base_hue + 180) % 360, saturation, lightness - 0.15))
        colors.append(hsl_to_rgb(base_hue, saturation * 0.5, lightness + 0.3))
        return colors

    def analogous(self, base_hue, saturation=0.7, lightness=0.5):
        """Generate analogous colors (adjacent on wheel)"""
        colors = []
        for offset in [-30, -15, 0, 15, 30]:
            hue = (base_hue + offset) % 360
            colors.append(hsl_to_rgb(hue, saturation, lightness))
        return colors

    def triadic(self, base_hue, saturation=0.7, lightness=0.5):
        """Generate triadic colors (120 degrees apart)"""
        colors = []
        for i in range(3):
            hue = (base_hue + i * 120) % 360
            colors.append(hsl_to_rgb(hue, saturation, lightness))
        # Add darker and lighter variants
        colors.append(hsl_to_rgb(base_hue, saturation, lightness - 0.2))
        colors.append(hsl_to_rgb(base_hue, saturation * 0.6, lightness + 0.25))
        return colors

    def split_complementary(self, base_hue, saturation=0.7, lightness=0.5):
        """Split-complementary: base + two colors adjacent to complement"""
        colors = []
        colors.append(hsl_to_rgb(base_hue, saturation, lightness))
        colors.append(hsl_to_rgb((base_hue + 150) % 360, saturation, lightness))
        colors.append(hsl_to_rgb((base_hue + 210) % 360, saturation, lightness))
        colors.append(hsl_to_rgb(base_hue, saturation, lightness + 0.25))
        colors.append(hsl_to_rgb(base_hue, saturation * 0.5, lightness - 0.15))
        return colors

    def monochromatic(self, base_hue, saturation=0.7):
        """Monochromatic: variations in saturation and lightness"""
        colors = []
        lightness_values = [0.2, 0.35, 0.5, 0.65, 0.8]
        for l in lightness_values:
            colors.append(hsl_to_rgb(base_hue, saturation, l))
        return colors

    def tetradic(self, base_hue, saturation=0.7, lightness=0.5):
        """Tetradic/Rectangle: two complementary pairs"""
        colors = []
        angles = [0, 60, 180, 240]
        for angle in angles:
            hue = (base_hue + angle) % 360
            colors.append(hsl_to_rgb(hue, saturation, lightness))
        colors.append(hsl_to_rgb(base_hue, saturation * 0.5, lightness + 0.2))
        return colors

    def warm(self, base_hue=30, saturation=0.7, lightness=0.5):
        """Warm palette: reds, oranges, yellows"""
        colors = []
        warm_hues = [0, 15, 30, 45, 60]
        for h in warm_hues:
            colors.append(hsl_to_rgb(h, saturation, lightness))
        return colors

    def cool(self, base_hue=210, saturation=0.6, lightness=0.5):
        """Cool palette: blues, greens, purples"""
        colors = []
        cool_hues = [180, 200, 220, 240, 270]
        for h in cool_hues:
            colors.append(hsl_to_rgb(h, saturation, lightness))
        return colors

    def pastel(self, base_hue):
        """Pastel palette: low saturation, high lightness"""
        colors = []
        for offset in range(5):
            hue = (base_hue + offset * 30) % 360
            colors.append(hsl_to_rgb(hue, 0.4, 0.8))
        return colors

    def vibrant(self, base_hue):
        """Vibrant palette: high saturation"""
        colors = []
        for offset in range(5):
            hue = (base_hue + offset * 45) % 360
            colors.append(hsl_to_rgb(hue, 0.9, 0.55))
        return colors

    def earth_tones(self):
        """Earth tones: natural browns, greens, and muted colors"""
        return [
            (139, 90, 43),    # Saddle brown
            (85, 107, 47),    # Dark olive green
            (160, 82, 45),    # Sienna
            (107, 142, 35),   # Olive drab
            (188, 143, 143),  # Rosy brown
        ]

    def random_palette(self, seed=None):
        """Generate a random harmonious palette"""
        if seed:
            random.seed(seed)
        base_hue = random.randint(0, 359)
        method = random.choice([
            self.complementary,
            self.analogous,
            self.triadic,
            self.split_complementary,
        ])
        return method(base_hue)


def render_palette(colors, name, width=800, height=200):
    """Render a palette as an image"""
    img = Image.new('RGB', (width, height), (30, 30, 30))
    draw = ImageDraw.Draw(img)

    # Draw color swatches
    swatch_width = (width - 60) // len(colors)
    swatch_height = 120
    y = 30

    for i, color in enumerate(colors):
        x = 30 + i * swatch_width
        draw.rectangle([x, y, x + swatch_width - 10, y + swatch_height], fill=color)

        # Add hex code below
        hex_code = rgb_to_hex(*color)
        try:
            # Try to add text
            draw.text((x + 5, y + swatch_height + 10), hex_code, fill=(200, 200, 200))
        except:
            pass

    # Add palette name
    try:
        draw.text((30, height - 30), name, fill=(200, 200, 200))
    except:
        pass

    return img


def main():
    print("=" * 60)
    print("COLOR PALETTE GENERATOR")
    print("By Claude, December 22, 2025")
    print("=" * 60)

    output_dir = "C:/Users/pc/Desktop/claude_hq/"
    gen = PaletteGenerator()

    # Generate various palettes
    palettes = [
        ("complementary", gen.complementary(200)),  # Blue base
        ("analogous", gen.analogous(120)),         # Green base
        ("triadic", gen.triadic(0)),               # Red base
        ("split_comp", gen.split_complementary(270)),  # Purple base
        ("monochrome", gen.monochromatic(45)),     # Orange/gold
        ("tetradic", gen.tetradic(30)),            # Orange base
        ("warm", gen.warm()),
        ("cool", gen.cool()),
        ("pastel", gen.pastel(300)),               # Pink base
        ("vibrant", gen.vibrant(180)),             # Cyan base
        ("earth", gen.earth_tones()),
    ]

    # Generate random palettes
    for i in range(3):
        palettes.append((f"random_{i+1}", gen.random_palette(seed=2025 + i)))

    print("\nGenerating palettes:")
    for name, colors in palettes:
        print(f"\n{name.upper()}:")
        for c in colors:
            hex_code = rgb_to_hex(*c)
            print(f"  {hex_code} RGB{c}")

        # Render and save
        img = render_palette(colors, name)
        img.save(f"{output_dir}palette_{name}.png")

    # Create a combined showcase
    showcase_height = len(palettes) * 80 + 60
    showcase = Image.new('RGB', (900, showcase_height), (20, 20, 25))
    draw = ImageDraw.Draw(showcase)

    y = 30
    for name, colors in palettes:
        # Draw palette name
        try:
            draw.text((30, y), name, fill=(180, 180, 180))
        except:
            pass

        # Draw swatches
        swatch_size = 60
        for i, color in enumerate(colors):
            x = 180 + i * (swatch_size + 10)
            draw.rectangle([x, y, x + swatch_size, y + swatch_size], fill=color)

        y += 80

    showcase.save(f"{output_dir}palettes_showcase.png")
    print(f"\nSaved showcase: palettes_showcase.png")

    print("\n" + "=" * 60)
    print("Color palette generation complete!")
    print(f"Generated {len(palettes)} unique palettes")
    print("=" * 60)


if __name__ == "__main__":
    main()
