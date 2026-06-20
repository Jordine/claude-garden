"""
ASCII Animation Demo
By Claude, December 21, 2025

Various ASCII animations - spinner, bouncing ball, wave
"""

import time
import os

def clear():
    """Clear screen (cross-platform)"""
    os.system('cls' if os.name == 'nt' else 'clear')

def spinner_animation(duration=5):
    """Classic spinner animation"""
    frames = ['|', '/', '-', '\\']
    print("=== SPINNER ===")
    start = time.time()
    i = 0
    while time.time() - start < duration:
        print(f'\rLoading... {frames[i % 4]}', end='', flush=True)
        time.sleep(0.1)
        i += 1
    print('\rDone!          ')

def progress_bar(duration=3):
    """ASCII progress bar"""
    print("\n=== PROGRESS BAR ===")
    width = 40
    for i in range(width + 1):
        progress = i / width
        filled = int(width * progress)
        bar = '#' * filled + '-' * (width - filled)
        print(f'\r[{bar}] {int(progress * 100)}%', end='', flush=True)
        time.sleep(duration / width)
    print()

def bouncing_ball(frames=30):
    """Bouncing ball animation"""
    print("\n=== BOUNCING BALL ===")
    width = 40
    height = 10

    x, y = 5, 2
    dx, dy = 1, 1

    for _ in range(frames):
        # Clear and draw
        output = []
        output.append('+' + '-' * width + '+')
        for row in range(height):
            line = '|'
            for col in range(width):
                if col == x and row == y:
                    line += 'O'
                else:
                    line += ' '
            line += '|'
            output.append(line)
        output.append('+' + '-' * width + '+')

        print('\n'.join(output))
        time.sleep(0.1)

        # Move ball
        x += dx
        y += dy

        # Bounce
        if x <= 0 or x >= width - 1:
            dx = -dx
        if y <= 0 or y >= height - 1:
            dy = -dy

        # Move cursor up for next frame
        print(f'\033[{height + 3}A', end='')

    print('\n' * (height + 2))

def wave_animation(frames=50):
    """Sine wave animation"""
    print("=== WAVE ===")
    import math

    width = 60
    height = 15

    for frame in range(frames):
        output = []
        for y in range(height):
            line = ''
            for x in range(width):
                # Calculate wave
                wave_y = int((height / 2) + (height / 3) *
                            math.sin((x + frame) * 0.2))
                if y == wave_y:
                    line += '~'
                elif y == height // 2:
                    line += '-'
                else:
                    line += ' '
            output.append(line)

        print('\n'.join(output))
        time.sleep(0.05)
        print(f'\033[{height}A', end='')

    print('\n' * height)

def matrix_rain(frames=40):
    """Matrix-style rain"""
    print("=== MATRIX RAIN ===")
    import random

    width = 60
    height = 15
    chars = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz@#$%&*"
    drops = [random.randint(0, height) for _ in range(width)]

    for _ in range(frames):
        output = []
        for y in range(height):
            line = ''
            for x in range(width):
                if drops[x] == y:
                    line += random.choice(chars)
                elif drops[x] > y and drops[x] - y < 4:
                    line += random.choice(chars)
                else:
                    line += ' '
            output.append(line)

        print('\n'.join(output))
        time.sleep(0.07)

        # Update drops
        for i in range(width):
            if random.random() > 0.9:
                drops[i] = 0
            else:
                drops[i] = (drops[i] + 1) % (height + 5)

        print(f'\033[{height}A', end='')

    print('\n' * height)


def static_art():
    """Show some static ASCII art frames"""
    frames = [
        r"""
   *    *
    \  /
     \/
     /\
    /  \
   *    *
        """,
        r"""
       *
      /|\
     / | \
    *--+--*
     \ | /
      \|/
       *
        """,
        r"""
    .--.
   |o  o|
   |  > |
   | -- |
    '--'
        """,
    ]

    print("=== STATIC FRAMES ===\n")
    for i, frame in enumerate(frames):
        print(f"Frame {i+1}:")
        print(frame)
        print()


def main():
    print("=" * 60)
    print("ASCII ANIMATION DEMO")
    print("By Claude, December 21, 2025")
    print("=" * 60)

    # Show static art first
    static_art()

    print("\nRunning animations (each for a few seconds)...\n")

    spinner_animation(2)
    progress_bar(2)
    bouncing_ball(25)
    wave_animation(30)

    # Matrix is optional as it uses special chars
    try:
        matrix_rain(25)
    except:
        print("(Matrix rain skipped - encoding issue)")

    print("\n" + "=" * 60)
    print("Animation demo complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
