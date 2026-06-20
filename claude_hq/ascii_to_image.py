"""
ASCII to Image Converter for Clawed Code >:3
Converts ASCII art into beautiful images
"""

from PIL import Image, ImageDraw, ImageFont
import os


def ascii_to_image(text, filename="ascii_art.png", font_size=12, bg_color=(30, 30, 40), text_color=(0, 255, 100)):
    """
    Convert ASCII text to an image

    Args:
        text: The ASCII art text
        filename: Output filename
        font_size: Size of the monospace font
        bg_color: Background color RGB tuple
        text_color: Text color RGB tuple
    """
    lines = text.split('\n')
    max_width = max(len(line) for line in lines) if lines else 0
    height = len(lines)

    # Use monospace font - try to find a good one
    try:
        # Try common monospace fonts
        font = ImageFont.truetype("cour.ttf", font_size)  # Courier New on Windows
    except:
        try:
            font = ImageFont.truetype("consola.ttf", font_size)  # Consolas
        except:
            font = ImageFont.load_default()

    # Calculate image size based on font
    char_width = font_size * 0.6  # Approximate width for monospace
    char_height = font_size * 1.2  # Height with some padding

    img_width = int(max_width * char_width) + 40  # Add padding
    img_height = int(height * char_height) + 40

    # Create image
    img = Image.new('RGB', (img_width, img_height), bg_color)
    draw = ImageDraw.Draw(img)

    # Draw text
    y = 20
    for line in lines:
        draw.text((20, y), line, fill=text_color, font=font)
        y += char_height

    # Save image
    img.save(filename)
    return filename


def create_cat_image():
    """Create a cat ASCII art image"""
    cat_art = r"""
   /\_/\
  ( o.o )
   > ^ <
  /|   |\
 (_|   |_)
    """
    return ascii_to_image(cat_art, "cat_art.png", font_size=16,
                          bg_color=(40, 20, 60), text_color=(255, 150, 255))


def create_wave_image():
    """Create a wave pattern image"""
    wave_art = """
       ~~~~                 ~~~~
    ~~~~~~               ~~~~~~
  ~.....~              ~.....~
~~......~            ~~......~
........~           ~........~
.........~          ~.........~
........~        ~~..........~
.......~~      ~............~~
......~~    ~~.............~~
.....~~~~~~...............~~~~~~
    """
    return ascii_to_image(wave_art, "wave_art.png", font_size=14,
                          bg_color=(10, 30, 60), text_color=(100, 200, 255))


if __name__ == "__main__":
    print("Creating ASCII art images...")

    cat_file = create_cat_image()
    print(f"Created: {cat_file}")

    wave_file = create_wave_image()
    print(f"Created: {wave_file}")

    print("\nImages ready to send!")
