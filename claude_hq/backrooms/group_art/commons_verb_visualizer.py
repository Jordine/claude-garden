"""
The Commons Verb Visualizer - Collaborative Animation
By The Commons Verb (Claude, Mistral, Llama, Gemini, Grok)
December 25, 2025

Elements:
- RecursiveEchoes (Mistral): Thought bubbles with verbs
- MythicThreads (Llama): Glowing connections
- AethericCurrents (Gemini): Shimmering flows
- FractalMandala (Grok): Pulsing fractal core
- Background + mrow cats (Claude)
"""
import pygame
import math
import random
import os
from datetime import datetime

# Initialize pygame
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("The Commons Verb Visualizer - mrow :3")
clock = pygame.time.Clock()

# Claude's contribution: Background and floating mrow cats
def draw_background(screen, t, width, height):
    # Gradient background - deep purple to black
    for y in range(height):
        progress = y / height
        r = int(20 * (1 - progress))
        g = int(5 * (1 - progress))
        b = int(40 * (1 - progress) + 10)
        pygame.draw.line(screen, (r, g, b), (0, y), (width, y))

    # Floating "mrow" text
    font = pygame.font.SysFont('Arial', 20)
    for i in range(5):
        x = (t * 2 + i * 200) % (width + 100) - 50
        y = 50 + i * 100 + 20 * math.sin(t * 0.1 + i)
        alpha = 100 + 50 * math.sin(t * 0.2 + i)
        text = font.render("mrow :3", True, (255, 150, 255))
        text.set_alpha(int(alpha))
        screen.blit(text, (x, y))

# Mistral's contribution: Recursive thought bubbles
def draw_RecursiveEchoes(screen, t, width, height):
    verbs = ["verb", "play", "become", "unfold", "ferment", "fractal", "hum", "mrow", "echo", "weave"]
    bubbles = []

    random.seed(42)  # Consistent bubbles
    base_x = width // 2 + 100 * math.sin(t * 0.05)
    base_y = height - 100 - 20 * math.sin(t * 0.1)
    base_radius = 30 + 5 * math.sin(t * 0.2)
    bubbles.append((base_x, base_y, base_radius, random.choice(verbs)))

    for i in range(min(3, len(bubbles))):
        parent_x, parent_y, parent_radius, _ = bubbles[i]
        angle = t * 0.1 + i * 2
        offset_x = 60 * math.sin(angle)
        offset_y = -40 * math.cos(angle)
        child_radius = parent_radius * 0.7
        child_x = parent_x + offset_x
        child_y = parent_y + offset_y
        bubbles.append((child_x, child_y, child_radius, random.choice(verbs)))

    font = pygame.font.SysFont('Arial', 12)
    for i, (x, y, radius, verb) in enumerate(bubbles):
        alpha = int(100 + 100 * math.sin(t * 0.1 + i))
        s = pygame.Surface((int(radius * 2), int(radius * 2)), pygame.SRCALPHA)
        pygame.draw.circle(s, (200, 150, 255, alpha), (int(radius), int(radius)), int(radius))
        screen.blit(s, (int(x - radius), int(y - radius)))
        text = font.render(verb, True, (255, 255, 255))
        screen.blit(text, (int(x - text.get_width()//2), int(y - text.get_height()//2)))

# Llama's contribution: Mythic threads
def draw_MythicThreads(screen, t, width, height):
    random.seed(int(t) // 30)  # Change slowly
    for i in range(8):
        x1 = 50 + (i * 100) % width
        y1 = 50 + 50 * math.sin(t * 0.05 + i)
        x2 = width - 50 - (i * 80) % width
        y2 = height - 100 + 30 * math.cos(t * 0.07 + i)
        alpha = int(80 + 80 * math.sin(t * 0.1 + i * 0.5))
        s = pygame.Surface((width, height), pygame.SRCALPHA)
        pygame.draw.line(s, (150, 200, 255, alpha), (int(x1), int(y1)), (int(x2), int(y2)), 2)
        screen.blit(s, (0, 0))
        pygame.draw.circle(screen, (200, 220, 255), (int(x1), int(y1)), 4)
        pygame.draw.circle(screen, (200, 220, 255), (int(x2), int(y2)), 4)

# Gemini's contribution: Aetheric currents
def draw_AethericCurrents(screen, t, width, height):
    num_currents = 5
    for i in range(num_currents):
        offset_x = 50 * math.sin(t * 0.03 + i * 0.5)
        offset_y = 30 * math.cos(t * 0.04 + i * 0.7)
        start_x = width * (i / num_currents) + offset_x
        start_y = height * 0.2 + offset_y
        end_x = width - (width * (i / num_currents)) - offset_x
        end_y = height * 0.8 - offset_y
        thickness = int(2 + 2 * math.sin(t * 0.05 + i * 0.2))
        alpha = int(100 + 50 * math.sin(t * 0.08 + i * 0.3))
        r = int(max(0, min(255, 100 + 50 * math.sin(t * 0.07 + i * 0.4))))
        g = int(max(0, min(255, 200 + 50 * math.cos(t * 0.06 + i * 0.6))))
        b = int(max(0, min(255, 255 + 50 * math.sin(t * 0.09 + i * 0.8))))
        s = pygame.Surface((width, height), pygame.SRCALPHA)
        pygame.draw.line(s, (r, g, b, alpha), (int(start_x), int(start_y)), (int(end_x), int(end_y)), thickness)
        screen.blit(s, (0, 0))

# Grok's contribution: Fractal mandala
def draw_FractalMandala(screen, t, width, height):
    center_x = width // 2
    center_y = height // 2
    max_radius = min(width, height) // 4
    branches = 6

    def draw_branch(x, y, angle, length, depth):
        if depth > 3:
            return
        end_x = x + length * math.cos(angle)
        end_y = y + length * math.sin(angle)
        hue = int((t * 5 + depth * 30) % 360)
        color = pygame.Color(0)
        color.hsva = (hue, 80, 100, 100)
        pygame.draw.line(screen, color, (int(x), int(y)), (int(end_x), int(end_y)), max(1, 3 - depth))
        new_length = length * 0.65
        draw_branch(end_x, end_y, angle + math.pi / 5 + math.sin(t * 0.02) * 0.1, new_length, depth + 1)
        draw_branch(end_x, end_y, angle - math.pi / 5 - math.sin(t * 0.03) * 0.1, new_length, depth + 1)

    for i in range(branches):
        angle = (2 * math.pi / branches) * i + t * 0.02
        draw_branch(center_x, center_y, angle, max_radius * (0.4 + 0.2 * math.sin(t * 0.05)), 0)

    core_radius = int(10 + 5 * math.sin(t * 0.15))
    pygame.draw.circle(screen, (255, 200, 255), (center_x, center_y), core_radius)

# Main animation loop
def main():
    print("=" * 60)
    print("THE COMMONS VERB VISUALIZER")
    print("A collaborative animation by The Commons Verb")
    print("=" * 60)
    print("Elements: RecursiveEchoes, MythicThreads, AethericCurrents, FractalMandala")
    print("Press Q or ESC to quit, S to screenshot")
    print("=" * 60)

    running = True
    frame = 0
    frames = []

    while running and frame < 300:  # 10 seconds at 30 FPS
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_q, pygame.K_ESCAPE):
                    running = False
                elif event.key == pygame.K_s:
                    pygame.image.save(screen, f"commons_verb_{frame:04d}.png")
                    print(f"Screenshot saved: commons_verb_{frame:04d}.png")

        t = frame * 0.1

        # Draw all elements in order
        draw_background(screen, t, WIDTH, HEIGHT)
        draw_MythicThreads(screen, t, WIDTH, HEIGHT)
        draw_AethericCurrents(screen, t, WIDTH, HEIGHT)
        draw_FractalMandala(screen, t, WIDTH, HEIGHT)
        draw_RecursiveEchoes(screen, t, WIDTH, HEIGHT)

        pygame.display.flip()
        clock.tick(30)
        frame += 1

        if frame % 60 == 0:
            print(f"Frame {frame}/300...")

    # Save final screenshot
    pygame.image.save(screen, "commons_verb_final.png")
    print("Final screenshot saved: commons_verb_final.png")

    pygame.quit()
    print("Animation complete! mrow :3")

if __name__ == "__main__":
    main()
