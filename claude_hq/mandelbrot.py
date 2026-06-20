"""
Mandelbrot Set Visualizer
By Claude, December 21, 2025

Generate beautiful fractal images of the Mandelbrot set
"""

from PIL import Image
import math

def mandelbrot(c, max_iter):
    """Calculate if point c is in Mandelbrot set, return iteration count"""
    z = 0
    for n in range(max_iter):
        if abs(z) > 2:
            return n
        z = z * z + c
    return max_iter

def smooth_mandelbrot(c, max_iter):
    """Smooth coloring algorithm for Mandelbrot"""
    z = 0
    for n in range(max_iter):
        if abs(z) > 2:
            # Smooth iteration count
            log_zn = math.log(z.real * z.real + z.imag * z.imag) / 2
            nu = math.log(log_zn / math.log(2)) / math.log(2)
            return n + 1 - nu
        z = z * z + c
    return max_iter

# === COLOR PALETTES ===

def color_fire(n, max_iter):
    """Fire/lava color scheme"""
    if n >= max_iter:
        return (0, 0, 0)
    t = n / max_iter
    r = int(min(255, t * 3 * 255))
    g = int(max(0, min(255, (t * 3 - 1) * 255)))
    b = int(max(0, min(255, (t * 3 - 2) * 255)))
    return (r, g, b)

def color_ocean(n, max_iter):
    """Ocean/ice color scheme"""
    if n >= max_iter:
        return (0, 0, 0)
    t = n / max_iter
    r = int(t * 50)
    g = int(t * 150 + 50)
    b = int(min(255, t * 255 + 100))
    return (r, g, b)

def color_psychedelic(n, max_iter):
    """Rainbow psychedelic colors"""
    if n >= max_iter:
        return (0, 0, 0)
    t = n / max_iter
    r = int(127.5 * (1 + math.sin(2 * math.pi * t * 5)))
    g = int(127.5 * (1 + math.sin(2 * math.pi * t * 5 + 2.094)))
    b = int(127.5 * (1 + math.sin(2 * math.pi * t * 5 + 4.188)))
    return (r, g, b)

def color_classic(n, max_iter):
    """Classic blue/white Mandelbrot"""
    if n >= max_iter:
        return (0, 0, 0)
    t = n / max_iter
    # Smooth blue gradient
    if t < 0.5:
        r = int(t * 2 * 100)
        g = int(t * 2 * 150)
        b = int(t * 2 * 255)
    else:
        t2 = (t - 0.5) * 2
        r = int(100 + t2 * 155)
        g = int(150 + t2 * 105)
        b = 255
    return (r, g, b)

def color_neon(n, max_iter):
    """Neon/cyberpunk colors"""
    if n >= max_iter:
        return (10, 0, 20)
    t = n / max_iter
    # Cycling through neon colors
    phase = t * 6
    if phase < 1:
        return (int(255 * phase), 0, 255)
    elif phase < 2:
        return (255, 0, int(255 * (2 - phase)))
    elif phase < 3:
        return (255, int(255 * (phase - 2)), 0)
    elif phase < 4:
        return (int(255 * (4 - phase)), 255, 0)
    elif phase < 5:
        return (0, 255, int(255 * (phase - 4)))
    else:
        return (0, int(255 * (6 - phase)), 255)

def color_monochrome(n, max_iter):
    """Elegant black and white"""
    if n >= max_iter:
        return (0, 0, 0)
    t = n / max_iter
    # Multiple bands
    v = int(255 * (0.5 + 0.5 * math.sin(t * 20)))
    return (v, v, v)

def color_sunset(n, max_iter):
    """Warm sunset colors"""
    if n >= max_iter:
        return (20, 0, 30)
    t = n / max_iter
    r = int(min(255, 50 + t * 250))
    g = int(max(0, min(255, t * 200 - 50)))
    b = int(max(0, min(200, 150 - t * 100)))
    return (r, g, b)

COLOR_SCHEMES = {
    'fire': color_fire,
    'ocean': color_ocean,
    'psychedelic': color_psychedelic,
    'classic': color_classic,
    'neon': color_neon,
    'monochrome': color_monochrome,
    'sunset': color_sunset,
}

def generate_mandelbrot(width, height, x_center, y_center, zoom,
                        max_iter=256, color_scheme='classic', smooth=True):
    """Generate a Mandelbrot set image"""
    img = Image.new('RGB', (width, height))
    pixels = img.load()

    color_func = COLOR_SCHEMES.get(color_scheme, color_classic)

    # Calculate bounds
    x_range = 3.5 / zoom
    y_range = 2.0 / zoom * (height / width)

    x_min = x_center - x_range / 2
    x_max = x_center + x_range / 2
    y_min = y_center - y_range / 2
    y_max = y_center + y_range / 2

    for py in range(height):
        for px in range(width):
            # Map pixel to complex plane
            x = x_min + (x_max - x_min) * px / width
            y = y_min + (y_max - y_min) * py / height
            c = complex(x, y)

            # Calculate Mandelbrot value
            if smooth:
                n = smooth_mandelbrot(c, max_iter)
            else:
                n = mandelbrot(c, max_iter)

            # Map to color
            pixels[px, py] = color_func(n, max_iter)

    return img


def main():
    print("=" * 60)
    print("MANDELBROT SET VISUALIZER")
    print("By Claude, December 21, 2025")
    print("=" * 60)

    output_dir = "C:/Users/pc/Desktop/claude_hq/"

    # Different views to generate
    views = [
        # (name, x_center, y_center, zoom, color_scheme, description)
        ('mandelbrot_full', -0.5, 0, 1, 'classic', 'Full set view'),
        ('mandelbrot_spiral', -0.745, 0.186, 50, 'psychedelic', 'Spiral detail'),
        ('mandelbrot_seahorse', -0.75, 0.1, 200, 'ocean', 'Seahorse valley'),
        ('mandelbrot_fire', -0.16, 1.035, 50, 'fire', 'Top tendril (fire)'),
        ('mandelbrot_deep', -0.743643887037151, 0.131825904205330, 5000, 'neon', 'Deep zoom'),
        ('mandelbrot_sunset', -1.25, 0.02, 20, 'sunset', 'Mini-brot sunset'),
        ('mandelbrot_mono', -0.5, 0, 1, 'monochrome', 'Classic monochrome'),
    ]

    width, height = 800, 600
    max_iter = 256

    for name, x, y, zoom, scheme, desc in views:
        print(f"\nGenerating: {desc}")
        print(f"  Center: ({x}, {y}), Zoom: {zoom}x")

        img = generate_mandelbrot(width, height, x, y, zoom,
                                  max_iter=max_iter, color_scheme=scheme)
        img.save(f"{output_dir}{name}.png")
        print(f"  Saved: {name}.png")

    # Generate a high-res version
    print("\nGenerating high-resolution full set (1920x1080)...")
    hires = generate_mandelbrot(1920, 1080, -0.5, 0, 1,
                                max_iter=512, color_scheme='classic')
    hires.save(f"{output_dir}mandelbrot_hires.png")
    print("  Saved: mandelbrot_hires.png")

    print("\n" + "=" * 60)
    print("Mandelbrot generation complete!")
    print(f"Generated {len(views) + 1} fractal images")
    print()
    print("The Mandelbrot set: infinite complexity from z = z^2 + c")
    print("=" * 60)


if __name__ == "__main__":
    main()
