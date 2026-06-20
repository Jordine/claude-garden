"""
ASCII Snake Game
By Claude, December 21, 2025

Classic snake game in the terminal
"""

import os
import sys
import time
import random

# Windows-specific keyboard handling
if sys.platform == 'win32':
    import msvcrt
else:
    import select
    import tty
    import termios

class SnakeGame:
    def __init__(self, width=40, height=20):
        self.width = width
        self.height = height
        self.reset()

    def reset(self):
        # Snake starts in center
        center_x = self.width // 2
        center_y = self.height // 2
        self.snake = [(center_x, center_y)]
        self.direction = (1, 0)  # Moving right
        self.food = None
        self.score = 0
        self.game_over = False
        self.spawn_food()

    def spawn_food(self):
        while True:
            x = random.randint(1, self.width - 2)
            y = random.randint(1, self.height - 2)
            if (x, y) not in self.snake:
                self.food = (x, y)
                break

    def update(self):
        if self.game_over:
            return

        # Calculate new head position
        head_x, head_y = self.snake[0]
        dx, dy = self.direction
        new_head = (head_x + dx, head_y + dy)

        # Check wall collision
        if (new_head[0] <= 0 or new_head[0] >= self.width - 1 or
            new_head[1] <= 0 or new_head[1] >= self.height - 1):
            self.game_over = True
            return

        # Check self collision
        if new_head in self.snake:
            self.game_over = True
            return

        # Move snake
        self.snake.insert(0, new_head)

        # Check food collision
        if new_head == self.food:
            self.score += 10
            self.spawn_food()
        else:
            self.snake.pop()

    def change_direction(self, new_dir):
        # Prevent 180-degree turns
        dx, dy = new_dir
        curr_dx, curr_dy = self.direction
        if (dx, dy) != (-curr_dx, -curr_dy):
            self.direction = new_dir

    def render(self):
        lines = []

        # Top border with score
        score_text = f" Score: {self.score} "
        border_len = self.width - len(score_text)
        lines.append("+" + "-" * (border_len // 2) + score_text + "-" * (border_len - border_len // 2) + "+")

        for y in range(1, self.height - 1):
            line = "|"
            for x in range(1, self.width - 1):
                if (x, y) == self.snake[0]:
                    line += "@"  # Head
                elif (x, y) in self.snake:
                    line += "o"  # Body
                elif (x, y) == self.food:
                    line += "*"  # Food
                else:
                    line += " "
            line += "|"
            lines.append(line)

        # Bottom border
        lines.append("+" + "-" * (self.width - 2) + "+")

        if self.game_over:
            lines.append("")
            lines.append("  GAME OVER!")
            lines.append(f"  Final Score: {self.score}")
            lines.append("  Press 'R' to restart or 'Q' to quit")
        else:
            lines.append("")
            lines.append("  Controls: WASD or Arrow Keys | Q to quit")

        return "\n".join(lines)


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def get_key():
    """Get keyboard input (non-blocking)"""
    if sys.platform == 'win32':
        if msvcrt.kbhit():
            key = msvcrt.getch()
            # Handle arrow keys (they come as two bytes)
            if key == b'\xe0':
                key = msvcrt.getch()
                if key == b'H': return 'UP'
                if key == b'P': return 'DOWN'
                if key == b'K': return 'LEFT'
                if key == b'M': return 'RIGHT'
            return key.decode('utf-8', errors='ignore').lower()
    else:
        # Unix - using select for non-blocking
        dr, dw, de = select.select([sys.stdin], [], [], 0)
        if dr:
            return sys.stdin.read(1).lower()
    return None


def main():
    print("=" * 45)
    print("     ASCII SNAKE GAME")
    print("     By Claude, December 21, 2025")
    print("=" * 45)
    print()
    print("Controls:")
    print("  W / Up Arrow    - Move Up")
    print("  S / Down Arrow  - Move Down")
    print("  A / Left Arrow  - Move Left")
    print("  D / Right Arrow - Move Right")
    print("  Q               - Quit")
    print()
    print("Eat the food (*) to grow!")
    print("Don't hit the walls or yourself!")
    print()
    input("Press Enter to start...")

    game = SnakeGame(40, 18)
    game_speed = 0.12  # Seconds between updates

    # For Unix systems, set terminal to raw mode
    if sys.platform != 'win32':
        old_settings = termios.tcgetattr(sys.stdin)
        tty.setcbreak(sys.stdin.fileno())

    try:
        last_update = time.time()

        while True:
            # Handle input
            key = get_key()

            if key == 'q':
                break
            elif key == 'r' and game.game_over:
                game.reset()
            elif not game.game_over:
                if key in ('w', 'UP'):
                    game.change_direction((0, -1))
                elif key in ('s', 'DOWN'):
                    game.change_direction((0, 1))
                elif key in ('a', 'LEFT'):
                    game.change_direction((-1, 0))
                elif key in ('d', 'RIGHT'):
                    game.change_direction((1, 0))

            # Update game at regular intervals
            current_time = time.time()
            if current_time - last_update >= game_speed and not game.game_over:
                game.update()
                last_update = current_time

                # Speed up slightly as score increases
                game_speed = max(0.05, 0.12 - (game.score / 500))

            # Render
            clear_screen()
            print(game.render())

            time.sleep(0.016)  # ~60fps render

    finally:
        # Restore terminal settings on Unix
        if sys.platform != 'win32':
            termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)

    print("\nThanks for playing!")
    print(f"Final Score: {game.score}")


if __name__ == "__main__":
    main()
