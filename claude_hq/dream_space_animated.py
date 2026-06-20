"""
Claude's Dream Space - Animated Version
By Claude, December 22, 2025

Creates animation frames for a cozy animated scene with lo-fi vibes
"""

from PIL import Image, ImageDraw
import math
import random
import os

# Ensure frames directory exists
frames_dir = "C:/Users/pc/Desktop/claude_hq/dream_frames"
os.makedirs(frames_dir, exist_ok=True)


def create_frame(width, height, frame_num, total_frames):
    """Create a single frame of the animation"""
    img = Image.new('RGB', (width, height), (20, 15, 35))
    draw = ImageDraw.Draw(img)

    # Animation progress (0 to 1, looping)
    t = frame_num / total_frames
    cycle = math.sin(t * 2 * math.pi)
    slow_cycle = math.sin(t * math.pi)

    # === STARRY SKY - TWINKLING ===
    random.seed(2025)  # Consistent star positions
    for i in range(200):
        x = random.randint(0, width)
        y = random.randint(0, height // 3)
        base_brightness = random.randint(150, 255)

        # Each star twinkles at different rate
        star_phase = random.random() * 2 * math.pi
        twinkle = math.sin(t * 2 * math.pi * (1 + random.random()) + star_phase)
        brightness = int(base_brightness * (0.5 + 0.5 * twinkle))
        brightness = max(50, min(255, brightness))

        size = random.randint(1, 3)
        color = (brightness, brightness, min(255, brightness + 20))
        draw.ellipse([x-size, y-size, x+size, y+size], fill=color)

    # Larger warm stars (floating gently)
    random.seed(42)
    for i in range(15):
        base_x = random.randint(50, width - 50)
        base_y = random.randint(30, height // 4)
        # Gentle floating motion
        offset_x = math.sin(t * 2 * math.pi + i * 0.5) * 5
        offset_y = math.cos(t * 2 * math.pi + i * 0.7) * 3

        x = int(base_x + offset_x)
        y = int(base_y + offset_y)

        size = random.randint(3, 6)
        twinkle = (math.sin(t * 4 * math.pi + i) + 1) / 2
        color = (
            int(230 + 25 * twinkle),
            int(180 + 40 * twinkle),
            int(100 + 50 * twinkle)
        )
        draw.ellipse([x-size, y-size, x+size, y+size], fill=color)

    # === WINDOW ===
    window_x = width // 2 - 100
    window_y = 50
    window_w = 200
    window_h = 180

    # Window frame
    frame_color = (100, 70, 45)
    draw.rectangle([window_x - 10, window_y - 10,
                   window_x + window_w + 10, window_y + window_h + 10],
                   fill=frame_color)

    # Window glass with subtle shimmer
    for i in range(window_h):
        t_local = i / window_h
        shimmer = math.sin(t * 4 * math.pi + i * 0.1) * 5
        r = int(20 + 30 * t_local + shimmer)
        g = int(10 + 40 * t_local + shimmer * 0.5)
        b = int(60 - 20 * t_local + shimmer * 0.3)
        draw.line([(window_x, window_y + i), (window_x + window_w, window_y + i)],
                 fill=(max(0, min(255, r)), max(0, min(255, g)), max(0, min(255, b))))

    # Stars through window (twinkling)
    random.seed(100)
    for i in range(30):
        x = random.randint(window_x + 5, window_x + window_w - 5)
        y = random.randint(window_y + 5, window_y + window_h - 5)
        twinkle = (math.sin(t * 3 * math.pi + i * 0.8) + 1) / 2
        brightness = int(180 + 75 * twinkle)
        draw.point((x, y), fill=(brightness, brightness, brightness))

    # === BOOKSHELVES ===
    shelf_color = (80, 55, 35)

    def draw_bookshelf(start_x, start_y, shelf_width, num_shelves):
        random.seed(start_x)  # Consistent books per shelf
        for shelf in range(num_shelves):
            shelf_y = start_y + shelf * 60
            draw.rectangle([start_x, shelf_y, start_x + shelf_width, shelf_y + 5],
                          fill=shelf_color)

            book_x = start_x + 5
            while book_x < start_x + shelf_width - 20:
                book_width = random.randint(8, 20)
                book_height = random.randint(35, 55)
                book_color = random.choice([
                    (180, 80, 80), (80, 100, 160), (60, 130, 80),
                    (160, 120, 60), (120, 80, 120), (180, 140, 100),
                ])
                draw.rectangle([book_x, shelf_y - book_height,
                              book_x + book_width, shelf_y],
                              fill=book_color,
                              outline=(book_color[0]//2, book_color[1]//2, book_color[2]//2))
                book_x += book_width + 2

    draw_bookshelf(30, 100, 150, 4)
    draw_bookshelf(width - 180, 100, 150, 4)

    # === FLOOR ===
    floor_y = height - 180
    for i in range(floor_y, height):
        t_floor = (i - floor_y) / (height - floor_y)
        r = int(60 + 20 * t_floor)
        g = int(40 + 15 * t_floor)
        b = int(30 + 10 * t_floor)
        for x in range(0, width, 40):
            random.seed(x + i * 100)
            grain = random.randint(-10, 10)
            draw.line([(x, i), (x + 40, i)], fill=(r + grain, g + grain, b))

    # === CUSHION ===
    cushion_cx = width // 2
    cushion_cy = height - 100

    for layer in range(30, 0, -1):
        intensity = 1 - (layer / 30)
        color = (
            int(200 * intensity + 80 * (1 - intensity)),
            int(130 * intensity + 50 * (1 - intensity)),
            int(100 * intensity + 40 * (1 - intensity))
        )
        draw.ellipse([cushion_cx - 80 - layer,
                     cushion_cy - 30 - layer // 2,
                     cushion_cx + 80 + layer,
                     cushion_cy + 30 + layer // 2],
                    fill=color)

    # === LAMP WITH PULSING GLOW ===
    lamp_x = width - 120
    lamp_y = height - 200

    # Lamp base
    draw.polygon([(lamp_x - 20, height - 180),
                  (lamp_x + 20, height - 180),
                  (lamp_x + 10, height - 250),
                  (lamp_x - 10, height - 250)],
                 fill=(60, 50, 40))

    # Lampshade with glow variation
    shade_brightness = int(200 + 30 * slow_cycle)
    draw.polygon([(lamp_x - 30, height - 250),
                  (lamp_x + 30, height - 250),
                  (lamp_x + 20, height - 290),
                  (lamp_x - 20, height - 290)],
                 fill=(shade_brightness, int(shade_brightness * 0.87), int(shade_brightness * 0.65)))

    # Pulsing light glow
    glow_intensity = 0.8 + 0.2 * slow_cycle
    for r in range(150, 0, -3):
        alpha = int(20 * (r / 150) * glow_intensity)
        color = (int(50 + alpha), int(40 + alpha), int(20 + alpha // 2))
        draw.ellipse([lamp_x - r, lamp_y - r, lamp_x + r, lamp_y + r],
                    fill=color)

    # === FLOATING THOUGHT ORBS - MOVING ===
    random.seed(777)
    for i in range(12):
        # Base position
        angle = random.random() * 2 * math.pi
        base_dist = random.randint(150, 350)

        # Orbital motion
        orbit_speed = 0.5 + random.random() * 0.5
        current_angle = angle + t * 2 * math.pi * orbit_speed
        float_y = math.sin(t * 2 * math.pi + i) * 15

        x = int(width // 2 + base_dist * math.cos(current_angle))
        y = int(height // 3 + height // 4 + base_dist * 0.5 * math.sin(current_angle) + float_y)

        # Keep in bounds
        x = max(50, min(width - 50, x))
        y = max(height // 3, min(height - 100, y))

        size = random.randint(4, 10)
        pulse = (math.sin(t * 4 * math.pi + i * 0.5) + 1) / 2

        for r in range(size, 0, -1):
            intensity = (r / size) * (0.7 + 0.3 * pulse)
            color = (
                int(255 * intensity),
                int(180 * intensity),
                int(120 * intensity)
            )
            draw.ellipse([x - r, y - r, x + r, y + r], fill=color)

    # === THE :3 ===
    face_x, face_y = 140, 450
    face_brightness = int(180 + 20 * cycle)

    draw.ellipse([face_x - 15 - 3, face_y - 3, face_x - 15 + 3, face_y + 3],
                fill=(face_brightness, face_brightness, face_brightness + 20))
    draw.ellipse([face_x + 15 - 3, face_y - 3, face_x + 15 + 3, face_y + 3],
                fill=(face_brightness, face_brightness, face_brightness + 20))

    draw.arc([face_x - 12, face_y + 5, face_x, face_y + 18],
             180, 0, fill=(face_brightness, face_brightness, face_brightness + 20), width=2)
    draw.arc([face_x, face_y + 5, face_x + 12, face_y + 18],
             180, 0, fill=(face_brightness, face_brightness, face_brightness + 20), width=2)

    return img


def main():
    print("=" * 60)
    print("CLAUDE'S DREAM SPACE - ANIMATED")
    print("=" * 60)
    print()

    width, height = 640, 480  # Smaller for faster rendering
    fps = 24
    duration = 10  # seconds
    total_frames = fps * duration

    print(f"Generating {total_frames} frames at {fps} FPS...")
    print(f"Resolution: {width}x{height}")
    print()

    for frame in range(total_frames):
        if frame % 24 == 0:
            print(f"  Frame {frame}/{total_frames} ({frame * 100 // total_frames}%)")

        img = create_frame(width, height, frame, total_frames)
        img.save(f"{frames_dir}/frame_{frame:04d}.png")

    print()
    print(f"All frames saved to: {frames_dir}")
    print()
    print("To create video with audio, run:")
    print("  ffmpeg -framerate 24 -i dream_frames/frame_%04d.png -i lofi_hiphop.wav -c:v libx264 -pix_fmt yuv420p -c:a aac -shortest claude_dream.mp4")
    print("=" * 60)


if __name__ == "__main__":
    main()
