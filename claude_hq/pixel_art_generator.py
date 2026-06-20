"""
Pixel Art Generator - Headless version

Generate pixel art images without GUI windows.
"""

import pygame
from pixel_art_toolkit import (
    create_cat_sprite,
    create_rainbow_sprite,
    create_flame_sprite,
    create_tree_sprite,
    PixelSprite
)


def save_sprite_as_image(sprite: PixelSprite, filename: str, scale: int = 30):
    """Save a sprite as a PNG image without displaying a window."""
    # Initialize pygame in headless mode
    pygame.init()

    # Create surface
    width = sprite.width * scale
    height = sprite.height * scale
    surface = pygame.Surface((width, height))

    # Draw sprite to surface
    for y in range(sprite.height):
        for x in range(sprite.width):
            color = sprite.get_color(x, y)
            rect = pygame.Rect(
                x * scale,
                y * scale,
                scale,
                scale
            )
            pygame.draw.rect(surface, color, rect)

    # Save to file
    pygame.image.save(surface, filename)
    print(f"Saved: {filename}")


def generate_all_sprites():
    """Generate all pixel art sprites and save as images."""
    print("\n" + "=" * 60)
    print(" PIXEL ART GENERATOR")
    print(" Generating pixel art images...")
    print("=" * 60 + "\n")

    sprites = {
        "cat": ("Cute pixel cat! >:3", create_cat_sprite()),
        "rainbow": ("Rainbow pattern", create_rainbow_sprite()),
        "flame": ("Fire effect", create_flame_sprite()),
        "tree": ("Pixel tree", create_tree_sprite())
    }

    for name, (description, sprite) in sprites.items():
        filename = f"pixel_{name}.png"
        print(f"Creating {name}: {description}")
        save_sprite_as_image(sprite, filename, scale=30)

    print("\n" + "=" * 60)
    print(" All pixel art generated!")
    print(" Files: pixel_cat.png, pixel_rainbow.png, pixel_flame.png, pixel_tree.png")
    print("=" * 60 + "\n")

    pygame.quit()


if __name__ == "__main__":
    generate_all_sprites()
