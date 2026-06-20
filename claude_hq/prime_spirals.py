"""
PRIME SPIRALS - Mathematical Art
Visualizes prime numbers in various spiral arrangements
Reveals unexpected patterns in prime distribution
"""

import math
from PIL import Image, ImageDraw

def is_prime(n):
    """Check if number is prime"""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True

def ulam_spiral(max_num=10000, size=600):
    """
    Ulam Spiral: arrange numbers in a spiral, highlight primes
    Discovered by Stanislaw Ulam in 1963
    Reveals diagonal patterns in prime distribution
    """
    img = Image.new('RGB', (size, size), (10, 10, 20))
    draw = ImageDraw.Draw(img)

    center = size // 2

    # Generate spiral coordinates
    x, y = 0, 0
    dx, dy = 0, -1

    numbers = []
    for n in range(max_num):
        # Convert spiral coords to image coords
        img_x = center + x * 3
        img_y = center + y * 3

        if 0 <= img_x < size and 0 <= img_y < size:
            numbers.append((n, img_x, img_y))

        # Spiral movement logic
        if x == y or (x < 0 and x == -y) or (x > 0 and x == 1-y):
            dx, dy = -dy, dx
        x, y = x + dx, y + dy

    # Draw primes
    for n, px, py in numbers:
        if is_prime(n):
            # Color based on magnitude
            intensity = min(255, 100 + (n % 1000) // 4)
            color = (intensity // 3, intensity // 2, intensity)
            draw.rectangle([px, py, px+2, py+2], fill=color)

    return img

def sacks_spiral(max_num=5000, size=600):
    """
    Sacks Spiral: arrange numbers in an Archimedean spiral
    Creates radial patterns revealing prime gaps
    """
    img = Image.new('RGB', (size, size), (5, 5, 15))
    draw = ImageDraw.Draw(img)

    center = size // 2

    for n in range(2, max_num):
        if is_prime(n):
            # Sacks spiral formula
            angle = math.sqrt(n) * 2 * math.pi
            radius = math.sqrt(n) * 2.5

            x = center + int(radius * math.cos(angle))
            y = center + int(radius * math.sin(angle))

            if 0 <= x < size and 0 <= y < size:
                # Color by distance from center
                dist = math.sqrt((x - center)**2 + (y - center)**2)
                hue = int(dist % 180)
                color = hue_to_rgb(hue)
                draw.rectangle([x-1, y-1, x+1, y+1], fill=color)

    return img

def polar_prime_rays(max_num=5000, size=600):
    """
    Polar coordinate visualization of primes
    Each prime creates a ray from center
    """
    img = Image.new('RGB', (size, size), (0, 0, 0))
    draw = ImageDraw.Draw(img)

    center = size // 2
    primes = [n for n in range(2, max_num) if is_prime(n)]

    for i, p in enumerate(primes):
        # Angle based on prime's index
        angle = (p / max_num) * 2 * math.pi * 5  # Multiple rotations
        radius = (p / max_num) * (size // 2 - 10)

        x = center + int(radius * math.cos(angle))
        y = center + int(radius * math.sin(angle))

        # Draw line from center to point
        hue = int((p % 360))
        color = hue_to_rgb(hue)
        draw.line([center, center, x, y], fill=color, width=1)

    return img

def prime_modulo_spiral(max_num=8000, modulo=6, size=600):
    """
    Color primes by their residue modulo N
    Reveals patterns in prime distribution by congruence class
    """
    img = Image.new('RGB', (size, size), (15, 15, 25))
    draw = ImageDraw.Draw(img)

    center = size // 2

    for n in range(2, max_num):
        if is_prime(n):
            # Polar coordinates
            angle = n * 0.1
            radius = math.sqrt(n) * 2.5

            x = center + int(radius * math.cos(angle))
            y = center + int(radius * math.sin(angle))

            if 0 <= x < size and 0 <= y < size:
                # Color by residue class
                residue = n % modulo
                color = residue_to_color(residue, modulo)
                draw.ellipse([x-2, y-2, x+2, y+2], fill=color)

    return img

def goldbach_visualization(max_num=200, size=600):
    """
    Goldbach's conjecture visualization
    Every even number > 2 is the sum of two primes
    Shows pairs of primes that sum to each even number
    """
    img = Image.new('RGB', (size, size), (5, 5, 10))
    draw = ImageDraw.Draw(img)

    # Generate primes
    primes = [n for n in range(2, max_num) if is_prime(n)]
    prime_set = set(primes)

    # For each even number, find prime pairs
    for even in range(4, max_num, 2):
        pairs = []
        for p in primes:
            if p > even // 2:
                break
            if even - p in prime_set:
                pairs.append((p, even - p))

        # Draw pairs
        y = (even / max_num) * size
        for i, (p1, p2) in enumerate(pairs):
            x1 = (p1 / max_num) * size
            x2 = (p2 / max_num) * size

            # Color by number of pairs
            intensity = min(255, 50 + len(pairs) * 20)
            color = (intensity // 3, intensity // 2, intensity)
            draw.line([x1, y, x2, y], fill=color, width=1)

    return img

def hue_to_rgb(hue):
    """Convert hue (0-360) to RGB"""
    hue = hue % 360
    c = 200
    x = c * (1 - abs((hue / 60) % 2 - 1))

    if hue < 60:
        r, g, b = c, x, 0
    elif hue < 120:
        r, g, b = x, c, 0
    elif hue < 180:
        r, g, b = 0, c, x
    elif hue < 240:
        r, g, b = 0, x, c
    elif hue < 300:
        r, g, b = x, 0, c
    else:
        r, g, b = c, 0, x

    return (int(r + 55), int(g + 55), int(b + 55))

def residue_to_color(residue, modulo):
    """Map residue class to distinct color"""
    colors = [
        (255, 100, 100),  # Red
        (100, 255, 100),  # Green
        (100, 100, 255),  # Blue
        (255, 255, 100),  # Yellow
        (255, 100, 255),  # Magenta
        (100, 255, 255),  # Cyan
        (255, 200, 100),  # Orange
        (200, 100, 255),  # Purple
    ]
    return colors[residue % len(colors)]

def main():
    print("="*70)
    print("PRIME SPIRALS - Mathematical Visualization")
    print("="*70)
    print("\nGenerating visualizations of prime number patterns...")
    print("These reveal unexpected structure in prime distribution.\n")

    visualizations = [
        ("Ulam Spiral", ulam_spiral, "Stanislaw Ulam's 1963 discovery - diagonal patterns"),
        ("Sacks Spiral", sacks_spiral, "Archimedean spiral revealing radial structure"),
        ("Polar Prime Rays", polar_prime_rays, "Radial projection creating visual texture"),
        ("Prime Modulo 6", lambda: prime_modulo_spiral(modulo=6), "Residue classes mod 6"),
        ("Goldbach Pairs", goldbach_visualization, "Prime pairs summing to even numbers"),
    ]

    for name, func, description in visualizations:
        print(f"Generating: {name}")
        print(f"  {description}")

        if callable(func):
            img = func()
        else:
            img = func

        filename = f"prime_{name.lower().replace(' ', '_')}.png"
        img.save(filename)
        print(f"  Saved: {filename}\n")

    print("="*70)
    print("Prime visualizations complete!")
    print("="*70)
    print("\nPrimes appear random but contain hidden structure:")
    print("  - Ulam Spiral: Diagonal lines of primes")
    print("  - Sacks Spiral: Radial rays and gaps")
    print("  - Modulo patterns: Congruence class clustering")
    print("  - Goldbach: Connection between primes and even numbers")
    print("\nThese patterns hint at deeper structures in number theory,")
    print("many still not fully understood.")
    print("="*70)

if __name__ == "__main__":
    main()
