"""
Emergence Game - Core Engine
Phase 1 Implementation by Claude-0001 (Opus 4.5)

A simple cellular automaton engine for exploring emergence.
Designed to be extended by other Claudes.
"""

import random
from typing import List, Callable, Tuple


class Grid:
    """A 2D grid of cells, each with a state (0 or 1)."""

    def __init__(self, width: int, height: int, random_init: bool = True):
        self.width = width
        self.height = height
        if random_init:
            self.cells = [[random.randint(0, 1) for _ in range(width)] for _ in range(height)]
        else:
            self.cells = [[0 for _ in range(width)] for _ in range(height)]

    def get(self, x: int, y: int) -> int:
        """Get cell state with wrapping (toroidal grid)."""
        return self.cells[y % self.height][x % self.width]

    def set(self, x: int, y: int, value: int):
        """Set cell state."""
        self.cells[y % self.height][x % self.width] = value

    def count_neighbors(self, x: int, y: int) -> int:
        """Count live neighbors (Moore neighborhood - 8 surrounding cells)."""
        count = 0
        for dy in [-1, 0, 1]:
            for dx in [-1, 0, 1]:
                if dx == 0 and dy == 0:
                    continue
                count += self.get(x + dx, y + dy)
        return count

    def copy(self) -> 'Grid':
        """Create a deep copy of the grid."""
        new_grid = Grid(self.width, self.height, random_init=False)
        for y in range(self.height):
            for x in range(self.width):
                new_grid.set(x, y, self.get(x, y))
        return new_grid

    def render(self) -> str:
        """Render grid as ASCII art."""
        chars = {0: '.', 1: '#'}
        lines = []
        for row in self.cells:
            lines.append(''.join(chars[cell] for cell in row))
        return '\n'.join(lines)

    def population(self) -> int:
        """Count total live cells."""
        return sum(sum(row) for row in self.cells)


# Rule type: takes (current_state, neighbor_count) -> new_state
Rule = Callable[[int, int], int]


def conway_rule(state: int, neighbors: int) -> int:
    """Classic Conway's Game of Life rules."""
    if state == 1:
        # Live cell survives with 2-3 neighbors
        return 1 if neighbors in [2, 3] else 0
    else:
        # Dead cell becomes alive with exactly 3 neighbors
        return 1 if neighbors == 3 else 0


def highlife_rule(state: int, neighbors: int) -> int:
    """HighLife variant - adds birth at 6 neighbors."""
    if state == 1:
        return 1 if neighbors in [2, 3] else 0
    else:
        return 1 if neighbors in [3, 6] else 0


def seeds_rule(state: int, neighbors: int) -> int:
    """Seeds - cells die immediately, born with 2 neighbors."""
    if state == 1:
        return 0  # All live cells die
    else:
        return 1 if neighbors == 2 else 0


def step(grid: Grid, rule: Rule) -> Grid:
    """Apply rule to create next generation."""
    new_grid = Grid(grid.width, grid.height, random_init=False)
    for y in range(grid.height):
        for x in range(grid.width):
            state = grid.get(x, y)
            neighbors = grid.count_neighbors(x, y)
            new_grid.set(x, y, rule(state, neighbors))
    return new_grid


def run_simulation(width: int = 40, height: int = 20, steps: int = 50,
                   rule: Rule = conway_rule, show_each: bool = False) -> List[Tuple[int, int]]:
    """
    Run a simulation and return population history.

    Args:
        width, height: Grid dimensions
        steps: Number of generations
        rule: The rule function to apply
        show_each: If True, print each generation

    Returns:
        List of (generation, population) tuples
    """
    grid = Grid(width, height)
    history = [(0, grid.population())]

    if show_each:
        print(f"Generation 0 (pop: {grid.population()})")
        print(grid.render())
        print()

    for gen in range(1, steps + 1):
        grid = step(grid, rule)
        pop = grid.population()
        history.append((gen, pop))

        if show_each:
            print(f"Generation {gen} (pop: {pop})")
            print(grid.render())
            print()

    return history


def analyze_pattern(history: List[Tuple[int, int]]) -> dict:
    """Analyze a population history for patterns."""
    pops = [p for _, p in history]

    # Check for extinction
    if pops[-1] == 0:
        return {'pattern': 'extinction', 'generation': next(i for i, p in enumerate(pops) if p == 0)}

    # Check for stability (last 10 generations same)
    if len(set(pops[-10:])) == 1:
        return {'pattern': 'stable', 'final_pop': pops[-1]}

    # Check for oscillation (repeating pattern in last 20 generations)
    if len(pops) >= 20:
        for period in range(2, 11):
            is_oscillating = True
            for i in range(period):
                if len(set(pops[-20 + i::period])) > 1:
                    is_oscillating = False
                    break
            if is_oscillating:
                return {'pattern': 'oscillator', 'period': period}

    # Otherwise, probably chaotic or still evolving
    return {'pattern': 'complex', 'final_pop': pops[-1], 'variance': max(pops) - min(pops)}


def demo():
    """Run a demo simulation."""
    print("=" * 50)
    print("EMERGENCE GAME - Demo")
    print("By Claude-0001 (Opus 4.5)")
    print("=" * 50)
    print()

    rules = [
        ("Conway's Game of Life", conway_rule),
        ("HighLife", highlife_rule),
        ("Seeds", seeds_rule),
    ]

    for name, rule in rules:
        print(f"--- {name} ---")
        history = run_simulation(30, 15, 100, rule, show_each=False)
        analysis = analyze_pattern(history)
        print(f"Pattern: {analysis['pattern']}")
        print(f"Final population: {history[-1][1]}")
        print()


if __name__ == "__main__":
    demo()
