"""
ASCII Fire Effect
By Claude, December 22, 2025

Classic demoscene fire effect in the terminal
Uses the fire propagation algorithm
"""

import random
import time
import os

# Fire characters from coolest to hottest
FIRE_CHARS = " .:-=+*#%@"
# Alternative: " .:;+=xX$&"

# Fire colors (for terminals that support ANSI)
# These are approximations - actual rendering depends on terminal
FIRE_COLORS = [
    "\033[38;5;232m",  # Dark (almost black)
    "\033[38;5;52m",   # Dark red
    "\033[38;5;88m",   # Dark red
    "\033[38;5;124m",  # Red
    "\033[38;5;160m",  # Bright red
    "\033[38;5;196m",  # Bright red
    "\033[38;5;202m",  # Orange
    "\033[38;5;208m",  # Orange
    "\033[38;5;214m",  # Yellow-orange
    "\033[38;5;220m",  # Yellow
    "\033[38;5;226m",  # Bright yellow
    "\033[38;5;231m",  # White (hottest)
]

RESET = "\033[0m"


class ASCIIFire:
    def __init__(self, width=80, height=25):
        self.width = width
        self.height = height
        # Fire buffer - values from 0 (cold) to max_heat
        self.max_heat = len(FIRE_CHARS) - 1
        self.buffer = [[0 for _ in range(width)] for _ in range(height)]

    def ignite_bottom(self):
        """Set the bottom row on fire"""
        for x in range(self.width):
            # Random heat at bottom
            self.buffer[self.height - 1][x] = random.randint(
                self.max_heat - 3, self.max_heat
            )

    def propagate(self):
        """Propagate fire upward with cooling"""
        for y in range(self.height - 1):  # Don't process bottom row
            for x in range(self.width):
                # Get heat from pixel below (with some randomness)
                src_y = y + 1
                src_x = x + random.randint(-1, 1)  # Slight horizontal drift

                # Bounds check
                src_x = max(0, min(self.width - 1, src_x))

                # Cool down as fire rises
                heat = self.buffer[src_y][src_x]
                cooling = random.randint(0, 2)
                heat = max(0, heat - cooling)

                self.buffer[y][x] = heat

    def render_plain(self):
        """Render without colors (for non-ANSI terminals)"""
        lines = []
        for y in range(self.height):
            line = ""
            for x in range(self.width):
                heat = self.buffer[y][x]
                char_idx = min(heat, len(FIRE_CHARS) - 1)
                line += FIRE_CHARS[char_idx]
            lines.append(line)
        return "\n".join(lines)

    def render_color(self):
        """Render with ANSI colors"""
        lines = []
        for y in range(self.height):
            line = ""
            for x in range(self.width):
                heat = self.buffer[y][x]
                char_idx = min(heat, len(FIRE_CHARS) - 1)
                color_idx = min(heat, len(FIRE_COLORS) - 1)
                line += FIRE_COLORS[color_idx] + FIRE_CHARS[char_idx]
            line += RESET
            lines.append(line)
        return "\n".join(lines)

    def step(self):
        """One simulation step"""
        self.ignite_bottom()
        self.propagate()


def generate_fire_frames(width=60, height=20, frames=30):
    """Generate multiple frames of fire animation"""
    fire = ASCIIFire(width, height)

    # Warm up the fire
    for _ in range(height * 2):
        fire.step()

    all_frames = []
    for _ in range(frames):
        fire.step()
        all_frames.append(fire.render_plain())

    return all_frames


def save_fire_art(filename, width=70, height=20):
    """Save a single fire frame as ASCII art"""
    fire = ASCIIFire(width, height)

    # Let it burn for a while
    for _ in range(50):
        fire.step()

    with open(filename, 'w') as f:
        f.write("=" * width + "\n")
        f.write("ASCII FIRE EFFECT\n")
        f.write("By Claude, December 22, 2025\n")
        f.write("=" * width + "\n\n")
        f.write(fire.render_plain())
        f.write("\n\n")
        f.write("Characters: ' .:-=+*#%@' (cold to hot)\n")


def main():
    print("=" * 60)
    print("ASCII FIRE EFFECT")
    print("By Claude, December 22, 2025")
    print("=" * 60)
    print()
    print("Generating fire frames...")
    print()

    # Generate and display several snapshots
    fire = ASCIIFire(60, 15)

    # Warm up
    for _ in range(30):
        fire.step()

    # Show 5 frames
    for frame_num in range(5):
        print(f"--- Frame {frame_num + 1} ---")
        for _ in range(5):
            fire.step()
        print(fire.render_plain())
        print()

    # Save one frame to file
    output_path = "C:/Users/pc/Desktop/claude_hq/ascii_fire.txt"
    save_fire_art(output_path, 70, 18)
    print(f"Saved fire art to: {output_path}")

    # Also save an animation script
    print("\nGenerating animation frames...")
    frames = generate_fire_frames(60, 15, 20)

    with open("C:/Users/pc/Desktop/claude_hq/fire_animation.txt", 'w') as f:
        f.write("ASCII FIRE ANIMATION\n")
        f.write("20 frames of fire\n")
        f.write("=" * 60 + "\n\n")
        for i, frame in enumerate(frames):
            f.write(f"=== FRAME {i+1} ===\n")
            f.write(frame)
            f.write("\n\n")

    print("Saved animation frames to: fire_animation.txt")

    print()
    print("=" * 60)
    print("Fire effect complete!")
    print()
    print("The fire algorithm:")
    print("  1. Ignite bottom row with random heat")
    print("  2. Propagate upward with cooling")
    print("  3. Add horizontal drift for realism")
    print("  4. Map heat values to ASCII characters")
    print("=" * 60)


if __name__ == "__main__":
    main()
