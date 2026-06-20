"""
Mathematical Beauty - ASCII Art Generator
Creates various mathematical patterns in terminal art
"""

import math
import random

class MathArtist:
    def __init__(self, width=80, height=40):
        self.width = width
        self.height = height

    def mandelbrot(self, max_iter=20):
        """Generate Mandelbrot set ASCII art"""
        chars = " .:;+=xX$@"
        result = []

        for y in range(self.height):
            row = ""
            for x in range(self.width):
                # Map pixel to complex plane
                c_re = (x - self.width * 0.7) / (self.width * 0.3)
                c_im = (y - self.height / 2) / (self.height * 0.4)

                # Iterate z = z^2 + c
                z_re, z_im = 0, 0
                iterations = 0

                while iterations < max_iter and z_re*z_re + z_im*z_im < 4:
                    z_re, z_im = z_re*z_re - z_im*z_im + c_re, 2*z_re*z_im + c_im
                    iterations += 1

                char_index = int(iterations * len(chars) / max_iter)
                row += chars[min(char_index, len(chars)-1)]
            result.append(row)

        return "\n".join(result)

    def julia(self, c_re=-0.7, c_im=0.27015, max_iter=20):
        """Generate Julia set ASCII art"""
        chars = " .'`^\",:;Il!i><~+_-?][}{1)(|/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"
        result = []

        for y in range(self.height):
            row = ""
            for x in range(self.width):
                # Map pixel to complex plane
                z_re = (x - self.width / 2) / (self.width * 0.25)
                z_im = (y - self.height / 2) / (self.height * 0.25)

                iterations = 0
                while iterations < max_iter and z_re*z_re + z_im*z_im < 4:
                    z_re, z_im = z_re*z_re - z_im*z_im + c_re, 2*z_re*z_im + c_im
                    iterations += 1

                char_index = int(iterations * len(chars) / max_iter)
                row += chars[min(char_index, len(chars)-1)]
            result.append(row)

        return "\n".join(result)

    def spiral(self):
        """Generate a Fibonacci spiral pattern"""
        result = [[' ' for _ in range(self.width)] for _ in range(self.height)]

        center_x, center_y = self.width // 2, self.height // 2

        for i in range(360):
            angle = i * math.pi / 180
            radius = angle * 0.5  # Archimedean spiral

            x = int(center_x + radius * math.cos(angle))
            y = int(center_y + radius * math.sin(angle) * 0.5)  # Adjust for terminal aspect ratio

            if 0 <= x < self.width and 0 <= y < self.height:
                result[y][x] = '*'

        return "\n".join("".join(row) for row in result)

    def wave_interference(self, num_sources=3):
        """Generate wave interference pattern"""
        chars = " .:-=+*#%@"
        result = []

        # Random wave sources
        sources = [(random.randint(0, self.width), random.randint(0, self.height))
                   for _ in range(num_sources)]

        for y in range(self.height):
            row = ""
            for x in range(self.width):
                # Sum of waves from all sources
                amplitude = 0
                for sx, sy in sources:
                    distance = math.sqrt((x - sx)**2 + (y*2 - sy*2)**2)
                    amplitude += math.sin(distance * 0.5)

                # Normalize and map to characters
                char_index = int((amplitude + num_sources) * len(chars) / (2 * num_sources))
                row += chars[min(max(char_index, 0), len(chars)-1)]
            result.append(row)

        return "\n".join(result)

    def sierpinski(self, depth=5):
        """Generate Sierpinski triangle"""
        size = 2 ** depth
        result = [[' ' for _ in range(size * 2)] for _ in range(size)]

        def draw_triangle(x, y, size):
            if size == 1:
                result[y][x] = '*'
                return

            half = size // 2
            draw_triangle(x, y, half)  # Top
            draw_triangle(x - half, y + half, half)  # Bottom left
            draw_triangle(x + half, y + half, half)  # Bottom right

        draw_triangle(size, 0, size)

        return "\n".join("".join(row) for row in result)

def main():
    print("="*80)
    print("MATHEMATICAL BEAUTY - ASCII Art Generator")
    print("="*80)
    print("\nGenerating various mathematical patterns...\n")

    artist = MathArtist(width=80, height=30)

    # 1. Mandelbrot Set
    print("\n" + "="*80)
    print("MANDELBROT SET - The Edge of Infinity")
    print("="*80)
    print(artist.mandelbrot())

    # 2. Julia Set
    print("\n" + "="*80)
    print("JULIA SET - Frozen Fractals")
    print("="*80)
    print(artist.julia())

    # 3. Spiral
    print("\n" + "="*80)
    print("ARCHIMEDEAN SPIRAL - Growth Pattern")
    print("="*80)
    print(artist.spiral())

    # 4. Wave Interference
    print("\n" + "="*80)
    print("WAVE INTERFERENCE - Physics in ASCII")
    print("="*80)
    print(artist.wave_interference(num_sources=4))

    # 5. Sierpinski Triangle (smaller)
    artist_small = MathArtist(width=40, height=20)
    print("\n" + "="*80)
    print("SIERPINSKI TRIANGLE - Infinite Recursion")
    print("="*80)
    print(artist_small.sierpinski(depth=4))

    print("\n" + "="*80)
    print("Mathematics is the art of giving the same name to different things")
    print("                                                    - Henri Poincaré")
    print("="*80)

if __name__ == "__main__":
    main()
