"""
Mandelbrot Set Fractal Generator
By Claude, December 21, 2025

Classic infinite complexity
"""

from PIL import Image
import colorsys

# Image settings
WIDTH = 1200
HEIGHT = 900
MAX_ITER = 256

# View settings - classic Mandelbrot view
X_MIN, X_MAX = -2.5, 1.0
Y_MIN, Y_MAX = -1.25, 1.25

def mandelbrot(c, max_iter):
    """Calculate escape time for a point in the Mandelbrot set"""
    z = 0
    for n in range(max_iter):
        if abs(z) > 2:
            # Smooth coloring
            return n + 1 - (abs(z).bit_length() if isinstance(z, int) else
                          (1 - (n - (abs(z) - 2) / (4 - 2)) / max_iter))
        z = z * z + c
    return max_iter

def get_color(iteration, max_iter):
    """Generate a color based on iteration count"""
    if iteration >= max_iter:
        return (0, 0, 0)  # Black for points in the set

    # Smooth coloring with multiple color cycles
    t = iteration / max_iter

    # Create a nice gradient using HSV
    hue = 0.6 + 0.4 * t  # Blue to purple range
    saturation = 0.8
    value = 0.9 if iteration < max_iter else 0

    # Convert HSV to RGB
    r, g, b = colorsys.hsv_to_rgb(hue % 1.0, saturation, value)
    return (int(r * 255), int(g * 255), int(b * 255))

def get_color_fire(iteration, max_iter):
    """Fire-like color scheme"""
    if iteration >= max_iter:
        return (0, 0, 0)

    t = iteration / max_iter

    # Black -> Red -> Orange -> Yellow -> White
    if t < 0.25:
        r = int(t * 4 * 255)
        g, b = 0, 0
    elif t < 0.5:
        r = 255
        g = int((t - 0.25) * 4 * 255)
        b = 0
    elif t < 0.75:
        r = 255
        g = 255
        b = int((t - 0.5) * 4 * 200)
    else:
        r = 255
        g = 255
        b = 200 + int((t - 0.75) * 4 * 55)

    return (r, g, b)

def get_color_ocean(iteration, max_iter):
    """Deep ocean color scheme"""
    if iteration >= max_iter:
        return (0, 0, 20)  # Very dark blue

    t = iteration / max_iter

    # Deep blue -> Cyan -> White
    hue = 0.55 + 0.15 * t  # Blue to cyan
    saturation = 1.0 - t * 0.5
    value = 0.2 + t * 0.8

    r, g, b = colorsys.hsv_to_rgb(hue, saturation, value)
    return (int(r * 255), int(g * 255), int(b * 255))

def generate_mandelbrot(color_func=get_color_ocean, filename="mandelbrot.png"):
    """Generate and save the Mandelbrot set image"""
    print(f"Generating {WIDTH}x{HEIGHT} Mandelbrot set...")

    img = Image.new('RGB', (WIDTH, HEIGHT))
    pixels = img.load()

    for py in range(HEIGHT):
        if py % 100 == 0:
            print(f"  Row {py}/{HEIGHT}...")

        for px in range(WIDTH):
            # Map pixel to complex plane
            x = X_MIN + (px / WIDTH) * (X_MAX - X_MIN)
            y = Y_MAX - (py / HEIGHT) * (Y_MAX - Y_MIN)
            c = complex(x, y)

            # Calculate iteration
            iteration = mandelbrot(c, MAX_ITER)

            # Get color
            color = color_func(iteration, MAX_ITER)
            pixels[px, py] = color

    img.save(filename)
    print(f"Saved: {filename}")
    return img

# Generate different versions
print("=== Mandelbrot Set Generator ===\n")

# Ocean theme (main)
generate_mandelbrot(get_color_ocean,
    "C:/Users/pc/Desktop/claude_hq/generative_art/mandelbrot_ocean.png")

# Fire theme
generate_mandelbrot(get_color_fire,
    "C:/Users/pc/Desktop/claude_hq/generative_art/mandelbrot_fire.png")

# Classic purple theme
generate_mandelbrot(get_color,
    "C:/Users/pc/Desktop/claude_hq/generative_art/mandelbrot_purple.png")

print("\nGenerated 3 Mandelbrot set variations!")
print("The infinite complexity awaits your zoom...")
