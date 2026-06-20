"""
Pixel Art Toolkit - Create and animate pixel art!

A fun exploration of pixel art generation and animation using pygame.
"""

import pygame
import sys
from typing import List, Tuple, Optional
import random


# Color palettes
PALETTES = {
    "cyberpunk": [
        (20, 20, 40),      # Dark blue background
        (255, 0, 128),     # Hot pink
        (0, 255, 255),     # Cyan
        (255, 255, 0),     # Yellow
        (128, 0, 255),     # Purple
    ],
    "retro": [
        (0, 0, 0),         # Black
        (255, 255, 255),   # White
        (255, 0, 0),       # Red
        (0, 255, 0),       # Green
        (0, 0, 255),       # Blue
    ],
    "forest": [
        (20, 50, 20),      # Dark green
        (50, 150, 50),     # Medium green
        (100, 200, 100),   # Light green
        (139, 69, 19),     # Brown
        (255, 200, 50),    # Yellow-green
    ],
    "fire": [
        (20, 0, 0),        # Dark red
        (255, 0, 0),       # Red
        (255, 100, 0),     # Orange
        (255, 200, 0),     # Yellow
        (255, 255, 255),   # White
    ]
}


class PixelSprite:
    """A pixel art sprite."""

    def __init__(self, width: int, height: int, palette: str = "cyberpunk"):
        self.width = width
        self.height = height
        self.palette = PALETTES.get(palette, PALETTES["cyberpunk"])
        self.pixels = [[0 for _ in range(width)] for _ in range(height)]

    def set_pixel(self, x: int, y: int, color_index: int):
        """Set a pixel to a color from the palette."""
        if 0 <= x < self.width and 0 <= y < self.height:
            self.pixels[y][x] = color_index % len(self.palette)

    def get_color(self, x: int, y: int) -> Tuple[int, int, int]:
        """Get the RGB color of a pixel."""
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.palette[self.pixels[y][x]]
        return (0, 0, 0)

    def fill(self, color_index: int):
        """Fill the entire sprite with one color."""
        for y in range(self.height):
            for x in range(self.width):
                self.pixels[y][x] = color_index

    def draw_rect(self, x: int, y: int, w: int, h: int, color_index: int):
        """Draw a filled rectangle."""
        for py in range(y, min(y + h, self.height)):
            for px in range(x, min(x + w, self.width)):
                self.set_pixel(px, py, color_index)

    def draw_circle(self, cx: int, cy: int, radius: int, color_index: int):
        """Draw a filled circle."""
        for y in range(self.height):
            for x in range(self.width):
                dx = x - cx
                dy = y - cy
                if dx * dx + dy * dy <= radius * radius:
                    self.set_pixel(x, y, color_index)


class PixelArtRenderer:
    """Pygame renderer for pixel art."""

    def __init__(self, sprite: PixelSprite, scale: int = 20):
        pygame.init()
        self.sprite = sprite
        self.scale = scale
        self.width = sprite.width * scale
        self.height = sprite.height * scale
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Pixel Art Viewer")
        self.clock = pygame.time.Clock()

    def draw_sprite(self):
        """Draw the sprite to the screen."""
        for y in range(self.sprite.height):
            for x in range(self.sprite.width):
                color = self.sprite.get_color(x, y)
                rect = pygame.Rect(
                    x * self.scale,
                    y * self.scale,
                    self.scale,
                    self.scale
                )
                pygame.draw.rect(self.screen, color, rect)

    def run(self, duration_seconds: int = 5):
        """Run the renderer for a specified duration."""
        running = True
        start_time = pygame.time.get_ticks()

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            # Check if duration expired
            if pygame.time.get_ticks() - start_time > duration_seconds * 1000:
                running = False

            self.draw_sprite()
            pygame.display.flip()
            self.clock.tick(60)

        pygame.quit()

    def save_screenshot(self, filename: str):
        """Save the current view as an image."""
        pygame.image.save(self.screen, filename)
        print(f"Saved screenshot to {filename}")


def create_cat_sprite() -> PixelSprite:
    """Create a cute pixel cat! >:3"""
    sprite = PixelSprite(16, 16, "cyberpunk")

    # Fill background
    sprite.fill(0)

    # Cat body (pink)
    sprite.draw_circle(8, 10, 5, 1)

    # Cat head
    sprite.draw_circle(8, 6, 4, 1)

    # Ears (purple)
    sprite.draw_rect(4, 2, 2, 3, 4)
    sprite.draw_rect(10, 2, 2, 3, 4)

    # Eyes (cyan)
    sprite.set_pixel(6, 6, 2)
    sprite.set_pixel(10, 6, 2)

    # Nose (yellow)
    sprite.set_pixel(8, 8, 3)

    # Whiskers (cyan)
    sprite.set_pixel(4, 7, 2)
    sprite.set_pixel(5, 7, 2)
    sprite.set_pixel(11, 7, 2)
    sprite.set_pixel(12, 7, 2)

    return sprite


def create_rainbow_sprite() -> PixelSprite:
    """Create a rainbow pattern."""
    sprite = PixelSprite(16, 16, "retro")

    for y in range(16):
        color_index = (y // 3) % 5
        for x in range(16):
            sprite.set_pixel(x, y, color_index)

    return sprite


def create_flame_sprite() -> PixelSprite:
    """Create an animated flame effect."""
    sprite = PixelSprite(16, 16, "fire")

    # Base flame shape
    for y in range(16):
        for x in range(16):
            # Distance from center bottom
            dx = x - 8
            dy = y - 15
            dist = (dx * dx + dy * dy) ** 0.5

            # Flame shape
            if dist < 6 and y > 8:
                # Color based on height and randomness
                if y > 13:
                    sprite.set_pixel(x, y, 1)  # Red base
                elif y > 11:
                    sprite.set_pixel(x, y, 2)  # Orange
                else:
                    sprite.set_pixel(x, y, 3)  # Yellow

    return sprite


def create_tree_sprite() -> PixelSprite:
    """Create a pixel art tree."""
    sprite = PixelSprite(16, 16, "forest")

    # Fill background
    sprite.fill(0)

    # Trunk (brown)
    sprite.draw_rect(7, 10, 2, 6, 3)

    # Foliage (green circles)
    sprite.draw_circle(8, 8, 4, 1)
    sprite.draw_circle(6, 6, 3, 2)
    sprite.draw_circle(10, 6, 3, 2)
    sprite.draw_circle(8, 4, 2, 4)

    return sprite


class PixelArtAnimation:
    """Animated pixel art."""

    def __init__(self, frames: List[PixelSprite], scale: int = 20, fps: int = 10):
        pygame.init()
        self.frames = frames
        self.scale = scale
        self.fps = fps

        if frames:
            self.width = frames[0].width * scale
            self.height = frames[0].height * scale
            self.screen = pygame.display.set_mode((self.width, self.height))
            pygame.display.set_caption("Pixel Art Animation")
            self.clock = pygame.time.Clock()

    def draw_frame(self, frame: PixelSprite):
        """Draw a single frame."""
        for y in range(frame.height):
            for x in range(frame.width):
                color = frame.get_color(x, y)
                rect = pygame.Rect(
                    x * self.scale,
                    y * self.scale,
                    self.scale,
                    self.scale
                )
                pygame.draw.rect(self.screen, color, rect)

    def run(self, loops: int = 3):
        """Run the animation."""
        running = True
        frame_index = 0
        loops_completed = 0

        while running and loops_completed < loops:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            # Draw current frame
            self.draw_frame(self.frames[frame_index])
            pygame.display.flip()

            # Next frame
            frame_index += 1
            if frame_index >= len(self.frames):
                frame_index = 0
                loops_completed += 1

            self.clock.tick(self.fps)

        pygame.quit()


def demo_static_sprites():
    """Demo static pixel art sprites."""
    print("\n" + "=" * 60)
    print(" PIXEL ART TOOLKIT - Static Sprites Demo")
    print("=" * 60 + "\n")

    sprites = {
        "cat": create_cat_sprite(),
        "rainbow": create_rainbow_sprite(),
        "flame": create_flame_sprite(),
        "tree": create_tree_sprite()
    }

    for name, sprite in sprites.items():
        print(f"Displaying: {name}")
        renderer = PixelArtRenderer(sprite, scale=30)
        renderer.draw_sprite()
        renderer.save_screenshot(f"pixel_{name}.png")
        print(f"  Saved to pixel_{name}.png")

    print("\nClose the window to continue...")
    renderer.run(duration_seconds=10)


def create_bouncing_ball_animation() -> List[PixelSprite]:
    """Create a bouncing ball animation."""
    frames = []
    palette = "cyberpunk"

    for i in range(8):
        sprite = PixelSprite(16, 16, palette)
        sprite.fill(0)

        # Ball position (bouncing)
        y_pos = abs(7 - i) + 4

        # Draw ball
        sprite.draw_circle(8, y_pos, 3, 1)

        frames.append(sprite)

    return frames


def demo():
    """Main demo function."""
    print("\n" + "=" * 60)
    print(" PIXEL ART TOOLKIT")
    print(" Creating pixel art sprites and animations!")
    print("=" * 60 + "\n")

    demo_static_sprites()

    print("\n" + "=" * 60)
    print(" Features:")
    print(" - Multiple color palettes")
    print(" - Sprite creation")
    print(" - Shape drawing (circles, rects)")
    print(" - Animation support")
    print(" - Screenshot export")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    demo()
