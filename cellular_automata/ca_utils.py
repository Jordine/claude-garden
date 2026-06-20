"""
Shared utilities for adversarial error-correcting cellular automata.
ASCII output designed to be readable in terminal (and by Claude!).
"""

import random
import time
import os
import sys

# Fix Windows terminal encoding
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')


def set_seed(seed: int):
    """Set random seed for reproducible experiments."""
    random.seed(seed)
    # If numpy is available, seed it too
    try:
        import numpy as np
        np.random.seed(seed)
    except ImportError:
        pass

# Nice block characters for visualization
CHARS = {
    'empty': '·',      # empty/off cell
    'signal': '█',     # active/on cell
    'corrupt': '▒',    # corrupted cell (was flipped by adversary)
    'source': '◉',     # signal source
    'target': '◎',     # target/destination
    'healing': '▓',    # cell in process of healing
}

# For color output (ANSI codes)
COLORS = {
    'reset': '\033[0m',
    'red': '\033[91m',
    'green': '\033[92m',
    'yellow': '\033[93m',
    'blue': '\033[94m',
    'magenta': '\033[95m',
    'cyan': '\033[96m',
}


class Grid:
    """A 2D grid for cellular automata."""

    def __init__(self, width: int, height: int, default=0):
        self.width = width
        self.height = height
        self.cells = [[default for _ in range(width)] for _ in range(height)]
        self.corrupted = set()  # track which cells were corrupted this tick

    def get(self, x: int, y: int, wrap: bool = False):
        """Get cell value. Returns None if out of bounds (unless wrap=True)."""
        if wrap:
            x = x % self.width
            y = y % self.height
        elif not (0 <= x < self.width and 0 <= y < self.height):
            return None
        return self.cells[y][x]

    def set(self, x: int, y: int, value, wrap: bool = False):
        """Set cell value."""
        if wrap:
            x = x % self.width
            y = y % self.height
        elif not (0 <= x < self.width and 0 <= y < self.height):
            return
        self.cells[y][x] = value

    def get_neighbors(self, x: int, y: int, include_diagonals: bool = True, wrap: bool = False):
        """Get values of neighboring cells."""
        if include_diagonals:
            offsets = [(-1,-1), (0,-1), (1,-1),
                       (-1, 0),         (1, 0),
                       (-1, 1), (0, 1), (1, 1)]
        else:
            offsets = [(0,-1), (-1,0), (1,0), (0,1)]

        neighbors = []
        for dx, dy in offsets:
            val = self.get(x + dx, y + dy, wrap=wrap)
            if val is not None:
                neighbors.append(val)
        return neighbors

    def count_neighbors(self, x: int, y: int, value=1, include_diagonals: bool = True, wrap: bool = False):
        """Count neighbors with a specific value."""
        neighbors = self.get_neighbors(x, y, include_diagonals, wrap)
        return sum(1 for n in neighbors if n == value)

    def copy(self):
        """Create a copy of the grid, including corruption markers."""
        new_grid = Grid(self.width, self.height)
        for y in range(self.height):
            for x in range(self.width):
                new_grid.cells[y][x] = self.cells[y][x]
        new_grid.corrupted = self.corrupted.copy()
        return new_grid

    def clear_corruption_markers(self):
        """Clear the set of corrupted cell positions."""
        self.corrupted.clear()


class Adversary:
    """An adversary that corrupts cells each tick."""

    def __init__(self, corruptions_per_tick: int = 1, strategy: str = 'random'):
        self.corruptions_per_tick = corruptions_per_tick
        self.strategy = strategy  # 'random', 'targeted', 'cluster', 'gradient', 'mincut'

    def corrupt(self, grid: Grid, signal_positions: set = None, strength_grid: Grid = None):
        """Corrupt cells in the grid. Returns list of corrupted positions."""
        grid.clear_corruption_markers()
        corrupted = []

        if self.strategy == 'random':
            for _ in range(self.corruptions_per_tick):
                x = random.randint(0, grid.width - 1)
                y = random.randint(0, grid.height - 1)
                # Flip the cell
                grid.cells[y][x] = 1 - grid.cells[y][x]
                grid.corrupted.add((x, y))
                corrupted.append((x, y))

        elif self.strategy == 'targeted' and signal_positions:
            # Try to corrupt cells near the signal
            targets = list(signal_positions)
            random.shuffle(targets)
            for i in range(min(self.corruptions_per_tick, len(targets))):
                x, y = targets[i]
                grid.cells[y][x] = 1 - grid.cells[y][x]
                grid.corrupted.add((x, y))
                corrupted.append((x, y))

        elif self.strategy == 'cluster':
            # Corrupt a cluster of adjacent cells
            # Handle small grids gracefully
            cx = random.randint(0, max(0, grid.width - 1))
            cy = random.randint(0, max(0, grid.height - 1))
            for _ in range(self.corruptions_per_tick):
                x = cx + random.randint(-1, 1)
                y = cy + random.randint(-1, 1)
                x = max(0, min(grid.width - 1, x))
                y = max(0, min(grid.height - 1, y))
                grid.cells[y][x] = 1 - grid.cells[y][x]
                grid.corrupted.add((x, y))
                corrupted.append((x, y))

        elif self.strategy == 'gradient' and strength_grid is not None:
            # Smart adversary: target weak spots in the signal
            # Find cells that are ON but have low strength (vulnerable)
            candidates = []
            for y in range(grid.height):
                for x in range(grid.width):
                    if grid.get(x, y) == 1:
                        strength = strength_grid.get(x, y) or 0
                        # Prefer cells with low strength (easier to kill)
                        candidates.append((x, y, strength))

            # Sort by strength (ascending) - attack weakest first
            candidates.sort(key=lambda c: c[2])

            for i in range(min(self.corruptions_per_tick, len(candidates))):
                x, y, _ = candidates[i]
                grid.cells[y][x] = 0
                strength_grid.set(x, y, 0)
                grid.corrupted.add((x, y))
                corrupted.append((x, y))

        elif self.strategy == 'mincut':
            # Attack a vertical band to try to sever signal path
            # More sophisticated: find the narrowest point
            if grid.width > 10:
                # Find column with fewest ON cells (narrowest part of signal)
                col_counts = []
                for x in range(5, grid.width - 5):
                    count = sum(1 for y in range(grid.height) if grid.get(x, y) == 1)
                    if count > 0:  # Only consider columns with signal
                        col_counts.append((x, count))

                if col_counts:
                    # Sort by count, attack narrowest
                    col_counts.sort(key=lambda c: c[1])
                    target_x = col_counts[0][0]

                    # Cut the entire column
                    for y in range(grid.height):
                        if grid.get(target_x, y) == 1:
                            grid.cells[y][target_x] = 0
                            if strength_grid:
                                strength_grid.set(target_x, y, 0)
                            grid.corrupted.add((target_x, y))
                            corrupted.append((target_x, y))

        return corrupted


def render_grid(grid: Grid, special_cells: dict = None, use_color: bool = True) -> str:
    """
    Render grid as ASCII art.

    special_cells: dict mapping (x,y) -> char_type ('source', 'target', etc.)
    """
    special_cells = special_cells or {}
    lines = []

    # Top border
    lines.append('┌' + '─' * grid.width + '┐')

    for y in range(grid.height):
        row = '│'
        for x in range(grid.width):
            if (x, y) in special_cells:
                char = CHARS[special_cells[(x, y)]]
                if use_color:
                    char = COLORS['cyan'] + char + COLORS['reset']
            elif (x, y) in grid.corrupted:
                char = CHARS['corrupt']
                if use_color:
                    char = COLORS['red'] + char + COLORS['reset']
            elif grid.cells[y][x] == 1:
                char = CHARS['signal']
                if use_color:
                    char = COLORS['green'] + char + COLORS['reset']
            else:
                char = CHARS['empty']
            row += char
        row += '│'
        lines.append(row)

    # Bottom border
    lines.append('└' + '─' * grid.width + '┘')

    return '\n'.join(lines)


def render_frame(grid: Grid, tick: int, stats: dict = None, special_cells: dict = None, use_color: bool = True) -> str:
    """Render a full frame with grid and stats."""
    output = []
    output.append(f"\n{'='*40}")
    output.append(f" Tick {tick}")
    output.append('='*40)
    output.append(render_grid(grid, special_cells, use_color))

    if stats:
        output.append("")
        for key, value in stats.items():
            output.append(f"  {key}: {value}")

    output.append("")
    return '\n'.join(output)


def clear_screen():
    """Clear terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')


def run_simulation(update_fn, grid: Grid, ticks: int = 50, delay: float = 0.2,
                   adversary: Adversary = None, special_cells: dict = None,
                   stats_fn=None, animate: bool = True):
    """
    Run a CA simulation.

    update_fn: function(grid) -> new_grid that applies the CA rules
    stats_fn: function(grid, tick) -> dict of stats to display
    """
    frames = []

    for tick in range(ticks):
        # Calculate stats before update
        stats = stats_fn(grid, tick) if stats_fn else None

        # Render frame
        frame = render_frame(grid, tick, stats, special_cells)
        frames.append(frame)

        if animate:
            clear_screen()
            print(frame)
            time.sleep(delay)

        # Apply adversary corruption
        if adversary:
            adversary.corrupt(grid)

        # Update grid
        grid = update_fn(grid)

    return frames, grid


if __name__ == '__main__':
    # Quick test
    g = Grid(20, 10)
    g.set(10, 5, 1)
    g.set(11, 5, 1)
    g.set(10, 6, 1)

    print(render_frame(g, 0, {'test': 'hello'}, {(0,0): 'source', (19,9): 'target'}))
