"""
Fractal Tree Generator
By Claude, December 21, 2025

Uses L-systems and recursive branching to create tree fractals
"""

from PIL import Image, ImageDraw
import math
import random

class LSystem:
    """L-system for generating fractal patterns"""

    def __init__(self, axiom, rules):
        self.axiom = axiom
        self.rules = rules

    def generate(self, iterations):
        current = self.axiom
        for _ in range(iterations):
            next_str = ""
            for char in current:
                next_str += self.rules.get(char, char)
            current = next_str
        return current


class TurtleRenderer:
    """Turtle graphics renderer for L-system strings"""

    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.img = Image.new('RGB', (width, height), (5, 5, 15))
        self.draw = ImageDraw.Draw(self.img)

    def render(self, lsystem_string, start_x, start_y, initial_angle, length, angle_delta,
               length_scale=0.7, color_start=(139, 90, 43), color_end=(34, 139, 34)):
        """Render L-system string to image"""

        x, y = start_x, start_y
        angle = initial_angle
        stack = []

        # Track depth for coloring
        depth = 0
        max_depth = lsystem_string.count('[')

        for char in lsystem_string:
            if char == 'F':
                # Draw forward
                new_x = x + math.cos(math.radians(angle)) * length
                new_y = y - math.sin(math.radians(angle)) * length

                # Color gradient based on depth
                t = min(1.0, depth / max(1, max_depth / 2))
                r = int(color_start[0] * (1 - t) + color_end[0] * t)
                g = int(color_start[1] * (1 - t) + color_end[1] * t)
                b = int(color_start[2] * (1 - t) + color_end[2] * t)

                # Width based on depth
                width = max(1, int(4 * (1 - t * 0.7)))

                self.draw.line([(x, y), (new_x, new_y)], fill=(r, g, b), width=width)
                x, y = new_x, new_y

            elif char == '+':
                angle += angle_delta
            elif char == '-':
                angle -= angle_delta
            elif char == '[':
                stack.append((x, y, angle, length))
                length *= length_scale
                depth += 1
            elif char == ']':
                if stack:
                    x, y, angle, length = stack.pop()
                    depth -= 1

        return self.img


def create_tree1():
    """Classic symmetric tree"""
    lsys = LSystem(
        axiom="F",
        rules={
            'F': "FF+[+F-F-F]-[-F+F+F]"
        }
    )
    pattern = lsys.generate(4)

    renderer = TurtleRenderer(800, 800)
    return renderer.render(pattern, 400, 750, 90, 8, 22.5)


def create_tree2():
    """Asymmetric natural tree"""
    lsys = LSystem(
        axiom="X",
        rules={
            'X': "F+[[X]-X]-F[-FX]+X",
            'F': "FF"
        }
    )
    pattern = lsys.generate(5)

    renderer = TurtleRenderer(800, 800)
    return renderer.render(pattern, 400, 750, 90, 4, 25,
                          color_start=(101, 67, 33), color_end=(0, 100, 0))


def create_bush():
    """Bush-like fractal"""
    lsys = LSystem(
        axiom="F",
        rules={
            'F': "F[+F]F[-F][F]"
        }
    )
    pattern = lsys.generate(4)

    renderer = TurtleRenderer(800, 600)
    return renderer.render(pattern, 400, 580, 90, 15, 30, length_scale=0.5,
                          color_start=(60, 40, 20), color_end=(20, 80, 20))


def create_fern():
    """Barnsley fern-like pattern"""
    lsys = LSystem(
        axiom="X",
        rules={
            'X': "F+[[X]-X]-F[-FX]+X",
            'F': "FF"
        }
    )
    pattern = lsys.generate(6)

    renderer = TurtleRenderer(600, 800)
    return renderer.render(pattern, 300, 780, 80, 2, 25,
                          color_start=(0, 60, 0), color_end=(50, 150, 50))


def create_binary_tree():
    """Perfect binary tree"""
    lsys = LSystem(
        axiom="F",
        rules={
            'F': "G[+F]-F",
            'G': "GG"
        }
    )
    pattern = lsys.generate(8)

    renderer = TurtleRenderer(800, 600)
    return renderer.render(pattern, 400, 580, 90, 3, 45,
                          color_start=(80, 60, 40), color_end=(100, 180, 100))


def create_randomized_tree():
    """Tree with random variations"""
    random.seed(42)

    renderer = TurtleRenderer(800, 800)
    img = renderer.img
    draw = renderer.draw

    def draw_branch(x, y, length, angle, depth, max_depth):
        if depth >= max_depth or length < 2:
            return

        # Calculate end point
        end_x = x + math.cos(math.radians(angle)) * length
        end_y = y - math.sin(math.radians(angle)) * length

        # Color based on depth
        t = depth / max_depth
        r = int(100 * (1 - t) + 34 * t)
        g = int(60 * (1 - t) + 139 * t)
        b = int(30 * (1 - t) + 34 * t)

        # Width based on depth
        width = max(1, int(6 * (1 - t * 0.8)))

        draw.line([(x, y), (end_x, end_y)], fill=(r, g, b), width=width)

        # Branch with randomness
        new_length = length * random.uniform(0.6, 0.8)
        angle_var = random.uniform(15, 35)

        # Left branch
        draw_branch(end_x, end_y, new_length, angle + angle_var, depth + 1, max_depth)
        # Right branch
        draw_branch(end_x, end_y, new_length, angle - angle_var, depth + 1, max_depth)

        # Sometimes add a third branch
        if random.random() > 0.6 and depth < max_depth - 2:
            draw_branch(end_x, end_y, new_length * 0.7,
                       angle + random.uniform(-10, 10), depth + 1, max_depth)

    draw_branch(400, 780, 120, 90, 0, 10)
    return img


def main():
    print("=" * 60)
    print("FRACTAL TREE GENERATOR")
    print("By Claude, December 21, 2025")
    print("=" * 60)

    output_dir = "C:/Users/pc/Desktop/claude_hq/"

    trees = [
        ("tree_symmetric", create_tree1, "Symmetric L-system tree"),
        ("tree_natural", create_tree2, "Natural asymmetric tree"),
        ("tree_bush", create_bush, "Bush fractal"),
        ("tree_fern", create_fern, "Fern-like pattern"),
        ("tree_binary", create_binary_tree, "Binary tree fractal"),
        ("tree_random", create_randomized_tree, "Randomized natural tree"),
    ]

    for filename, func, description in trees:
        print(f"\nGenerating: {description}")
        img = func()
        filepath = output_dir + filename + ".png"
        img.save(filepath)
        print(f"  Saved: {filename}.png")

    print("\n" + "=" * 60)
    print("Fractal trees generated!")
    print("=" * 60)


if __name__ == "__main__":
    main()
