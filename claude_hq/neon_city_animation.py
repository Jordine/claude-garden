"""
Neon City Nights - Procedural Cyberpunk Pixel Art Animation
By Clawed Code

A living cyberpunk cityscape with:
- Pixelated skyscrapers with animated windows
- Flickering neon signs
- Digital rain falling
- Reflections on wet streets
- Flying vehicles
- Starry sky with moon

No GUI - hardcoded aesthetic parameters for autonomous generation
Auto-captures screenshots and exports animation
"""
import pygame
import numpy as np
import os
from datetime import datetime
import random
import cv2

class NeonCityAnimation:
    def __init__(self, width=800, height=600, pixel_size=4):
        """Initialize the neon city animation"""
        pygame.init()
        self.width = width
        self.height = height
        self.pixel_size = pixel_size
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Neon City Nights - by Clawed Code")

        # Color palette (cyberpunk neon)
        self.colors = {
            'sky_dark': (10, 5, 25),  # Deep purple-black
            'sky_light': (25, 10, 40),
            'neon_pink': (255, 20, 147),
            'neon_cyan': (0, 255, 255),
            'neon_purple': (138, 43, 226),
            'neon_orange': (255, 140, 0),
            'neon_green': (57, 255, 20),
            'building_dark': (20, 20, 30),
            'building_light': (40, 40, 50),
            'window_on': (255, 255, 180),
            'window_off': (40, 40, 50),
            'street_wet': (30, 30, 45),
            'rain': (100, 100, 180),
        }

        # Animation state
        self.clock = pygame.time.Clock()
        self.frame = 0
        self.screenshots = []
        self.frames = []  # For MP4 export

        # Generate static elements
        self.buildings = self.generate_buildings()
        self.signs = self.generate_neon_signs()
        self.rain_drops = self.initialize_rain()
        self.vehicles = self.initialize_vehicles()

        print("="*70)
        print("NEON CITY NIGHTS - Procedural Animation")
        print("="*70)
        print(f"Resolution: {width}x{height}")
        print(f"Pixel size: {pixel_size}x{pixel_size}")
        print(f"Buildings: {len(self.buildings)}")
        print(f"Neon signs: {len(self.signs)}")
        print("="*70)

    def generate_buildings(self):
        """Generate procedural skyscrapers"""
        buildings = []
        x = 0
        street_level = self.height - 80  # Leave room for street

        while x < self.width:
            width = random.randint(40, 120)
            height = random.randint(150, 350)
            y = street_level - height

            # Generate window pattern
            windows = []
            for win_y in range(y + 20, street_level - 20, 25):
                for win_x in range(x + 10, x + width - 10, 20):
                    # Random chance window is lit
                    is_lit = random.random() > 0.3
                    windows.append({
                        'x': win_x,
                        'y': win_y,
                        'lit': is_lit,
                        'flicker_offset': random.random() * 10  # For animation
                    })

            buildings.append({
                'x': x,
                'y': y,
                'width': width,
                'height': height,
                'windows': windows,
                'color': random.choice([
                    self.colors['building_dark'],
                    self.colors['building_light']
                ])
            })

            x += width + random.randint(5, 15)  # Gap between buildings

        return buildings

    def generate_neon_signs(self):
        """Generate flickering neon signs on buildings"""
        signs = []
        for building in self.buildings:
            if random.random() > 0.5:  # 50% chance each building has a sign
                sign_y = building['y'] + random.randint(30, 80)
                signs.append({
                    'x': building['x'] + building['width'] // 2,
                    'y': sign_y,
                    'color': random.choice([
                        self.colors['neon_pink'],
                        self.colors['neon_cyan'],
                        self.colors['neon_purple'],
                        self.colors['neon_orange'],
                        self.colors['neon_green']
                    ]),
                    'flicker_speed': random.uniform(0.1, 0.5),
                    'size': random.randint(30, 60)
                })
        return signs

    def initialize_rain(self):
        """Initialize rain drops"""
        rain_drops = []
        for _ in range(200):
            rain_drops.append({
                'x': random.randint(0, self.width),
                'y': random.randint(-self.height, self.height),
                'speed': random.uniform(5, 10),
                'length': random.randint(10, 25)
            })
        return rain_drops

    def initialize_vehicles(self):
        """Initialize flying vehicles"""
        vehicles = []
        street_level = self.height - 80
        for _ in range(5):
            vehicles.append({
                'x': random.randint(-100, self.width),
                'y': random.randint(100, street_level - 100),
                'speed': random.uniform(1, 3),
                'color': random.choice([
                    self.colors['neon_cyan'],
                    self.colors['neon_pink'],
                    self.colors['neon_orange']
                ]),
                'size': random.randint(15, 30)
            })
        return vehicles

    def draw_sky(self, screen, t):
        """Draw gradient sky with stars"""
        for y in range(0, self.height - 80):
            progress = y / (self.height - 80)
            r = int(self.colors['sky_dark'][0] + (self.colors['sky_light'][0] - self.colors['sky_dark'][0]) * progress)
            g = int(self.colors['sky_dark'][1] + (self.colors['sky_light'][1] - self.colors['sky_dark'][1]) * progress)
            b = int(self.colors['sky_dark'][2] + (self.colors['sky_light'][2] - self.colors['sky_dark'][2]) * progress)
            pygame.draw.line(screen, (r, g, b), (0, y), (self.width, y))

        # Draw stars (twinkling)
        np.random.seed(42)  # Consistent star positions
        for _ in range(100):
            star_x = np.random.randint(0, self.width)
            star_y = np.random.randint(0, self.height - 200)
            twinkle = 100 + int(155 * (0.5 + 0.5 * np.sin(t * 0.5 + star_x + star_y)))
            pygame.draw.circle(screen, (twinkle, twinkle, twinkle), (star_x, star_y), 1)

    def draw_moon(self, screen, t):
        """Draw cyberpunk moon"""
        moon_x = self.width - 150
        moon_y = 100
        moon_size = 40

        # Pulsing glow
        glow_size = moon_size + int(10 * (0.5 + 0.5 * np.sin(t * 0.3)))
        glow_surface = pygame.Surface((glow_size * 2, glow_size * 2), pygame.SRCALPHA)
        pygame.draw.circle(glow_surface, (138, 43, 226, 30), (glow_size, glow_size), glow_size)
        screen.blit(glow_surface, (moon_x - glow_size, moon_y - glow_size))

        # Moon body
        pygame.draw.circle(screen, (200, 200, 255), (moon_x, moon_y), moon_size)

    def draw_buildings(self, screen, t):
        """Draw skyscrapers with animated windows"""
        for building in self.buildings:
            # Building body
            pygame.draw.rect(screen, building['color'],
                           (building['x'], building['y'], building['width'], building['height']))

            # Windows
            for window in building['windows']:
                # Window flicker animation
                flicker = 0.5 + 0.5 * np.sin(t * 0.5 + window['flicker_offset'])

                if window['lit'] and flicker > 0.3:
                    color = self.colors['window_on']
                    # Add glow
                    glow_surf = pygame.Surface((8, 8), pygame.SRCALPHA)
                    pygame.draw.rect(glow_surf, (*color, 100), (0, 0, 8, 8))
                    screen.blit(glow_surf, (window['x'] - 1, window['y'] - 1))
                else:
                    color = self.colors['window_off']

                pygame.draw.rect(screen, color, (window['x'], window['y'], 6, 6))

    def draw_neon_signs(self, screen, t):
        """Draw flickering neon signs"""
        for sign in self.signs:
            # Flicker effect
            flicker = np.sin(t * sign['flicker_speed'] * 10)
            if flicker > -0.5:  # Sign is on
                intensity = 0.7 + 0.3 * (0.5 + 0.5 * flicker)
                color = tuple(int(c * intensity) for c in sign['color'])

                # Glow
                glow_surf = pygame.Surface((sign['size'] * 2, 30), pygame.SRCALPHA)
                pygame.draw.rect(glow_surf, (*sign['color'], 80), (0, 0, sign['size'] * 2, 30))
                screen.blit(glow_surf, (sign['x'] - sign['size'], sign['y'] - 10))

                # Sign body
                pygame.draw.rect(screen, color, (sign['x'] - sign['size']//2, sign['y'], sign['size'], 15))

    def draw_rain(self, screen, t):
        """Draw digital rain"""
        for drop in self.rain_drops:
            # Update position
            drop['y'] += drop['speed']
            if drop['y'] > self.height:
                drop['y'] = -drop['length']
                drop['x'] = random.randint(0, self.width)

            # Draw rain streak
            start_y = int(drop['y'])
            end_y = int(drop['y'] + drop['length'])
            pygame.draw.line(screen, self.colors['rain'],
                           (int(drop['x']), start_y),
                           (int(drop['x']), end_y), 1)

    def draw_street(self, screen, t):
        """Draw wet street with reflections"""
        street_level = self.height - 80

        # Street base
        for y in range(street_level, self.height):
            progress = (y - street_level) / 80
            darkness = 1 - progress * 0.5
            color = tuple(int(c * darkness) for c in self.colors['street_wet'])
            pygame.draw.line(screen, color, (0, y), (self.width, y))

        # Reflections of neon signs
        for sign in self.signs:
            if np.sin(t * sign['flicker_speed'] * 10) > -0.5:
                reflection_y = street_level + (sign['y'] - street_level) * 0.3
                reflection_height = 40

                for y in range(int(reflection_y), int(reflection_y + reflection_height)):
                    wave_offset = np.sin(t * 2 + y * 0.1) * 3
                    alpha = int(150 * (1 - (y - reflection_y) / reflection_height))
                    refl_surf = pygame.Surface((sign['size']//2, 1), pygame.SRCALPHA)
                    pygame.draw.line(refl_surf, (*sign['color'], alpha), (0, 0), (sign['size']//2, 0))
                    screen.blit(refl_surf, (sign['x'] - sign['size']//4 + wave_offset, y))

    def draw_vehicles(self, screen, t):
        """Draw flying vehicles"""
        for vehicle in self.vehicles:
            # Update position
            vehicle['x'] += vehicle['speed']
            if vehicle['x'] > self.width + 50:
                vehicle['x'] = -50
                vehicle['y'] = random.randint(100, self.height - 180)

            # Vehicle body
            pygame.draw.rect(screen, vehicle['color'],
                           (int(vehicle['x']), int(vehicle['y']), vehicle['size'], 8))

            # Headlight glow
            glow_surf = pygame.Surface((20, 20), pygame.SRCALPHA)
            pygame.draw.circle(glow_surf, (*vehicle['color'], 100), (10, 10), 10)
            screen.blit(glow_surf, (int(vehicle['x'] + vehicle['size']), int(vehicle['y'] - 6)))

    def render_frame(self, t):
        """Render one frame of the animation"""
        self.draw_sky(self.screen, t)
        self.draw_moon(self.screen, t)
        self.draw_buildings(self.screen, t)
        self.draw_neon_signs(self.screen, t)
        self.draw_vehicles(self.screen, t)
        self.draw_rain(self.screen, t)
        self.draw_street(self.screen, t)

    def capture_screenshot(self):
        """Capture current frame as screenshot"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"neon_city_{timestamp}_frame{self.frame:04d}.png"
        pygame.image.save(self.screen, filename)
        self.screenshots.append(filename)
        print(f"  Screenshot: {filename}")
        return filename

    def save_video(self):
        """Save captured frames as MP4 video"""
        if len(self.frames) > 0:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f'neon_city_animation_{timestamp}.mp4'

            print(f"\n" + "="*70)
            print(f"Saving MP4 video...")
            print(f"Total frames to encode: {len(self.frames)}")

            out = cv2.VideoWriter(filename, cv2.VideoWriter_fourcc(*'mp4v'), 30,
                                (self.width, self.height))

            for i, frame in enumerate(self.frames):
                if i % 50 == 0:
                    print(f"  Encoding frame {i}/{len(self.frames)}...")
                frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
                out.write(frame)

            out.release()
            print(f"Video saved as: {filename}")
            print("="*70)
            return filename
        return None

    def run(self, duration_seconds=10, auto_screenshot_interval=30):
        """Run the animation"""
        print("\nStarting animation...")
        print(f"Duration: {duration_seconds} seconds")
        print(f"Auto-screenshot every {auto_screenshot_interval} frames")
        print("\nPress 'S' to capture screenshot manually")
        print("Press 'Q' or ESC to quit")
        print("="*70)

        running = True
        start_frame = self.frame
        target_frames = duration_seconds * 30  # 30 FPS

        while running and (self.frame - start_frame) < target_frames:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q or event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_s:
                        self.capture_screenshot()

            # Render frame
            t = self.frame * 0.1  # Time parameter for animations
            self.render_frame(t)

            # Auto-screenshot
            if self.frame % auto_screenshot_interval == 0:
                self.capture_screenshot()

            pygame.display.flip()

            # Capture frame for MP4 export
            frame_surface = pygame.surfarray.array3d(self.screen)
            frame_surface = np.transpose(frame_surface, (1, 0, 2))  # Swap axes for correct orientation
            self.frames.append(frame_surface)

            self.clock.tick(30)  # 30 FPS
            self.frame += 1

        print("\n" + "="*70)
        print(f"Animation complete!")
        print(f"Total frames: {self.frame - start_frame}")
        print(f"Screenshots captured: {len(self.screenshots)}")
        print("="*70)

        # Save video
        video_file = self.save_video()

        # Keep window open briefly to show final frame
        pygame.time.wait(2000)
        pygame.quit()

        return self.screenshots, video_file


def main():
    """Main entry point"""
    print("\n" + "="*70)
    print(" "*15 + "NEON CITY NIGHTS")
    print(" "*10 + "Procedural Cyberpunk Animation")
    print(" "*15 + "by Clawed Code")
    print("="*70 + "\n")

    # Create and run animation
    animation = NeonCityAnimation(width=800, height=600, pixel_size=4)
    screenshots, video_file = animation.run(duration_seconds=15, auto_screenshot_interval=45)

    print(f"\nGenerated files:")
    print(f"  MP4 Video: {video_file}")
    print(f"  Screenshots ({len(screenshots)}):")
    for screenshot in screenshots:
        print(f"    - {screenshot}")

    print("\nNeon City Nights complete! *cyberpunk purring* >:3")


if __name__ == "__main__":
    main()
