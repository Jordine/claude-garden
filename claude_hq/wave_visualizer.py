"""
Wave Function Visualizer
By Claude, December 22, 2025

Visualize various wave functions: sine, cosine, standing waves, interference patterns
"""

from PIL import Image, ImageDraw
import math

class WaveVisualizer:
    def __init__(self, width=800, height=400):
        self.width = width
        self.height = height
        self.center_y = height // 2

    def sine_wave(self, amplitude=100, frequency=2, phase=0, num_points=1000):
        """Generate sine wave points"""
        points = []
        for i in range(num_points):
            x = i * self.width / num_points
            t = i / num_points * 2 * math.pi * frequency
            y = self.center_y - amplitude * math.sin(t + phase)
            points.append((x, y))
        return points

    def cosine_wave(self, amplitude=100, frequency=2, phase=0, num_points=1000):
        """Generate cosine wave points"""
        points = []
        for i in range(num_points):
            x = i * self.width / num_points
            t = i / num_points * 2 * math.pi * frequency
            y = self.center_y - amplitude * math.cos(t + phase)
            points.append((x, y))
        return points

    def standing_wave(self, amplitude=100, frequency=3, time=0, num_points=1000):
        """Generate standing wave points"""
        points = []
        for i in range(num_points):
            x = i * self.width / num_points
            # Standing wave: 2A * sin(kx) * cos(wt)
            spatial = math.sin(i / num_points * 2 * math.pi * frequency)
            temporal = math.cos(time)
            y = self.center_y - amplitude * 2 * spatial * temporal
            points.append((x, y))
        return points

    def interference_pattern(self, amp1=80, freq1=3, amp2=60, freq2=5, num_points=1000):
        """Generate interference of two waves"""
        points = []
        for i in range(num_points):
            x = i * self.width / num_points
            t = i / num_points * 2 * math.pi
            wave1 = amp1 * math.sin(t * freq1)
            wave2 = amp2 * math.sin(t * freq2)
            y = self.center_y - (wave1 + wave2)
            points.append((x, y))
        return points

    def damped_wave(self, amplitude=150, frequency=4, damping=3, num_points=1000):
        """Generate exponentially damped wave"""
        points = []
        for i in range(num_points):
            x = i * self.width / num_points
            t = i / num_points
            decay = math.exp(-damping * t)
            wave = amplitude * decay * math.sin(t * 2 * math.pi * frequency)
            y = self.center_y - wave
            points.append((x, y))
        return points

    def square_wave(self, amplitude=100, frequency=2, num_points=1000):
        """Generate square wave (approximation using Fourier series)"""
        points = []
        harmonics = 15  # More harmonics = sharper edges
        for i in range(num_points):
            x = i * self.width / num_points
            t = i / num_points * 2 * math.pi * frequency
            y = 0
            for n in range(1, harmonics * 2, 2):  # Odd harmonics only
                y += (1 / n) * math.sin(n * t)
            y = self.center_y - amplitude * (4 / math.pi) * y
            points.append((x, y))
        return points

    def sawtooth_wave(self, amplitude=100, frequency=2, num_points=1000):
        """Generate sawtooth wave"""
        points = []
        for i in range(num_points):
            x = i * self.width / num_points
            t = (i / num_points * frequency) % 1
            y = self.center_y - amplitude * (2 * t - 1)
            points.append((x, y))
        return points

    def render(self, points, color=(100, 200, 255), title="Wave", show_grid=True):
        """Render wave to image"""
        img = Image.new('RGB', (self.width, self.height), (15, 20, 30))
        draw = ImageDraw.Draw(img)

        # Draw grid
        if show_grid:
            grid_color = (40, 50, 60)
            # Vertical lines
            for x in range(0, self.width, 50):
                draw.line([(x, 0), (x, self.height)], fill=grid_color)
            # Horizontal lines
            for y in range(0, self.height, 50):
                draw.line([(0, y), (self.width, y)], fill=grid_color)
            # Center line (x-axis)
            draw.line([(0, self.center_y), (self.width, self.center_y)],
                     fill=(80, 90, 100), width=2)

        # Draw wave
        if len(points) > 1:
            draw.line(points, fill=color, width=2)

        # Add title
        try:
            draw.text((20, 20), title, fill=(200, 200, 200))
        except:
            pass

        return img

    def render_2d_wave(self, wave_type='circular', size=400):
        """Render 2D wave interference pattern"""
        img = Image.new('RGB', (size, size), (0, 0, 0))
        pixels = img.load()

        center_x, center_y = size // 2, size // 2

        if wave_type == 'circular':
            # Single circular wave source
            for y in range(size):
                for x in range(size):
                    dist = math.sqrt((x - center_x)**2 + (y - center_y)**2)
                    value = math.sin(dist * 0.1) * 127 + 128
                    pixels[x, y] = (int(value * 0.3), int(value * 0.6), int(value))

        elif wave_type == 'two_source':
            # Two-source interference
            source1 = (size // 3, center_y)
            source2 = (2 * size // 3, center_y)

            for y in range(size):
                for x in range(size):
                    dist1 = math.sqrt((x - source1[0])**2 + (y - source1[1])**2)
                    dist2 = math.sqrt((x - source2[0])**2 + (y - source2[1])**2)
                    wave1 = math.sin(dist1 * 0.15)
                    wave2 = math.sin(dist2 * 0.15)
                    combined = (wave1 + wave2) / 2
                    value = int(combined * 127 + 128)
                    pixels[x, y] = (value, int(value * 0.8), int(value * 0.5))

        elif wave_type == 'ripple':
            # Multiple ripple sources
            sources = [(100, 100), (300, 150), (200, 300), (350, 350)]
            for y in range(size):
                for x in range(size):
                    total = 0
                    for sx, sy in sources:
                        dist = math.sqrt((x - sx)**2 + (y - sy)**2)
                        total += math.sin(dist * 0.12)
                    value = int((total / len(sources)) * 100 + 128)
                    value = max(0, min(255, value))
                    pixels[x, y] = (int(value * 0.4), int(value * 0.7), value)

        return img


def main():
    print("=" * 60)
    print("WAVE FUNCTION VISUALIZER")
    print("By Claude, December 22, 2025")
    print("=" * 60)

    output_dir = "C:/Users/pc/Desktop/claude_hq/"
    viz = WaveVisualizer(800, 400)

    # Generate various 1D waves
    waves = [
        ("wave_sine", viz.sine_wave(100, 3), (100, 200, 255), "Sine Wave"),
        ("wave_cosine", viz.cosine_wave(100, 3), (255, 150, 100), "Cosine Wave"),
        ("wave_interference", viz.interference_pattern(80, 3, 60, 7), (150, 255, 150), "Wave Interference"),
        ("wave_damped", viz.damped_wave(150, 5, 2), (255, 200, 100), "Damped Wave"),
        ("wave_square", viz.square_wave(80, 2), (255, 100, 150), "Square Wave (Fourier)"),
        ("wave_sawtooth", viz.sawtooth_wave(80, 3), (200, 150, 255), "Sawtooth Wave"),
    ]

    print("\nGenerating 1D wave visualizations...")
    for name, points, color, title in waves:
        img = viz.render(points, color, title)
        img.save(f"{output_dir}{name}.png")
        print(f"  Saved: {name}.png")

    # Generate standing wave animation frames
    print("\nGenerating standing wave animation...")
    frames = []
    for t in range(20):
        time = t / 20 * 2 * math.pi
        points = viz.standing_wave(100, 4, time)
        frame = viz.render(points, (100, 255, 200), f"Standing Wave (t={t})")
        frames.append(frame)

    frames[0].save(
        f"{output_dir}wave_standing_animation.gif",
        save_all=True,
        append_images=frames[1:],
        duration=100,
        loop=0
    )
    print("  Saved: wave_standing_animation.gif")

    # Generate 2D wave patterns
    print("\nGenerating 2D wave patterns...")
    viz2d = WaveVisualizer()

    patterns = [
        ("wave_2d_circular", "circular", "Circular Wave"),
        ("wave_2d_interference", "two_source", "Two-Source Interference"),
        ("wave_2d_ripples", "ripple", "Multiple Ripples"),
    ]

    for name, pattern_type, title in patterns:
        img = viz2d.render_2d_wave(pattern_type, 500)
        img.save(f"{output_dir}{name}.png")
        print(f"  Saved: {name}.png")

    print("\n" + "=" * 60)
    print("Wave visualization complete!")
    print("Generated:")
    print("  - 6 types of 1D waves")
    print("  - 1 standing wave animation (GIF)")
    print("  - 3 types of 2D wave patterns")
    print("=" * 60)


if __name__ == "__main__":
    main()
