"""
Robust Signal Propagation CA

A signal propagates from a source through a medium. The adversary can flip cells,
but local majority rules allow the signal to survive and reach the destination.

Key idea: No central voting mechanism! The "voting" happens through local physics.
Each cell decides its state based on its neighbors - that's it.
"""

from ca_utils import Grid, Adversary, render_frame, clear_screen
import time
import sys
import random

# Fix Windows terminal encoding
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')


def create_initial_grid(width: int = 30, height: int = 15) -> Grid:
    """Create the initial grid with empty cells."""
    return Grid(width, height, default=0)


def update_signal(grid: Grid, source_pos: tuple, strength_grid: Grid = None,
                  threshold: float = 0.3, decay: float = 0.95) -> Grid:
    """
    Update the grid using local majority rules.

    Rules:
    - Source always emits (stays ON)
    - A cell turns ON if enough neighbors are ON (local majority)
    - A cell stays ON if it has support from neighbors
    - Cells can turn OFF if isolated (no neighbor support)

    This creates a spreading wave that's robust to local corruption because
    the signal has multiple paths and cells reinforce each other.
    """
    new_grid = grid.copy()
    sx, sy = source_pos

    for y in range(grid.height):
        for x in range(grid.width):
            # Source always stays on
            if (x, y) == source_pos:
                new_grid.set(x, y, 1)
                continue

            # Count ON neighbors
            neighbors = grid.get_neighbors(x, y, include_diagonals=True, wrap=False)
            if not neighbors:
                continue

            on_count = sum(neighbors)
            total = len(neighbors)
            on_ratio = on_count / total

            current = grid.get(x, y)

            # Local majority rule with hysteresis
            # Easier to turn on than to turn off (robustness)
            if current == 0:
                # Turn ON if enough neighbors are on
                if on_ratio >= threshold:
                    new_grid.set(x, y, 1)
            else:
                # Stay ON if we have some support, turn off if isolated
                if on_ratio >= threshold * 0.5:  # Lower threshold to stay on
                    new_grid.set(x, y, 1)
                else:
                    new_grid.set(x, y, 0)

    return new_grid


def update_signal_wave(grid: Grid, source_pos: tuple, tick: int) -> Grid:
    """
    Alternative: Wave-based propagation with redundancy.

    Signal spreads outward in waves. Multiple paths provide redundancy.
    Local majority smooths out corrupted cells.
    """
    new_grid = grid.copy()
    sx, sy = source_pos

    for y in range(grid.height):
        for x in range(grid.width):
            # Source pulses
            if (x, y) == source_pos:
                new_grid.set(x, y, 1)
                continue

            # Get neighbor info
            on_neighbors = grid.count_neighbors(x, y, value=1, include_diagonals=True)
            total_neighbors = len(grid.get_neighbors(x, y, include_diagonals=True))

            if total_neighbors == 0:
                continue

            current = grid.get(x, y)

            # Distance from source affects behavior
            dist = abs(x - sx) + abs(y - sy)

            # Wave propagation: turn on if we have on-neighbors and we're in the wavefront
            # Majority rule: stay on if we have support
            if current == 0:
                # Turn on if 2+ neighbors are on (spreading)
                if on_neighbors >= 2:
                    new_grid.set(x, y, 1)
            else:
                # Stay on if we have at least 1 neighbor support
                # This creates a persistent wave that's hard to erase
                if on_neighbors >= 1:
                    new_grid.set(x, y, 1)
                else:
                    new_grid.set(x, y, 0)

    return new_grid


def update_robust_majority(grid: Grid, source_pos: tuple, tick: int,
                          strength_grid: Grid = None) -> tuple:
    """
    Signal propagation with strength/decay.

    Each cell has a "strength" value 0-9. Source emits at strength 9.
    Signal spreads to neighbors, gaining strength from ON neighbors.
    Cells decay each tick unless reinforced.

    This creates a dynamic where:
    - Signal must continuously flow from source
    - Corruption can weaken the signal
    - Local majority helps signal recover
    - If corruption breaks all paths, signal dies out
    """
    new_grid = grid.copy()
    sx, sy = source_pos

    if strength_grid is None:
        strength_grid = Grid(grid.width, grid.height, default=0)

    new_strength = strength_grid.copy()

    for y in range(grid.height):
        for x in range(grid.width):
            # Source always at max strength
            if abs(x - sx) <= 1 and abs(y - sy) <= 1:
                new_grid.set(x, y, 1)
                new_strength.set(x, y, 9)
                continue

            # Get neighbor strengths
            neighbor_strengths = []
            for dx in [-1, 0, 1]:
                for dy in [-1, 0, 1]:
                    if dx == 0 and dy == 0:
                        continue
                    s = strength_grid.get(x + dx, y + dy)
                    if s is not None:
                        neighbor_strengths.append(s)

            if not neighbor_strengths:
                continue

            current = grid.get(x, y)
            current_strength = strength_grid.get(x, y)

            # Max neighbor strength (signal flows from strongest neighbor)
            max_neighbor = max(neighbor_strengths)
            # Average neighbor strength (local consensus)
            avg_neighbor = sum(neighbor_strengths) / len(neighbor_strengths)

            # Strength propagation without distance decay
            # Signal maintains strength if it has strong neighbors
            # This allows it to propagate indefinitely while still being cuttable
            if max_neighbor >= 3:
                # Strong signal nearby - propagate at slightly reduced strength
                # Consensus bonus: if many neighbors agree, maintain full strength
                strong_neighbors = sum(1 for s in neighbor_strengths if s >= 5)
                if strong_neighbors >= 3:
                    # Strong consensus - maintain strength
                    new_strength.set(x, y, max_neighbor)
                else:
                    # Some decay without consensus
                    new_strength.set(x, y, max(3, max_neighbor - 1))
                new_grid.set(x, y, 1)
            elif max_neighbor >= 1 and current_strength >= 3:
                # Weak signal but we had strength - decay slowly
                new_strength.set(x, y, current_strength - 1)
                new_grid.set(x, y, 1 if current_strength > 2 else 0)
            else:
                # No signal or too weak - die
                new_strength.set(x, y, 0)
                new_grid.set(x, y, 0)

    return new_grid, new_strength


# Keep old version for reference
def update_robust_majority_old(grid: Grid, source_pos: tuple, tick: int) -> Grid:
    """Original majority rule (no decay)."""
    new_grid = grid.copy()
    sx, sy = source_pos

    for y in range(grid.height):
        for x in range(grid.width):
            if abs(x - sx) <= 1 and abs(y - sy) <= 1:
                new_grid.set(x, y, 1)
                continue

            neighbors_on = grid.count_neighbors(x, y, value=1, include_diagonals=True)
            total = len(grid.get_neighbors(x, y, include_diagonals=True))
            if total == 0:
                continue
            current = grid.get(x, y)

            if current == 0:
                if neighbors_on >= 3:
                    new_grid.set(x, y, 1)
            else:
                if neighbors_on < 3:
                    new_grid.set(x, y, 0)

    return new_grid


def get_stats(grid: Grid, source_pos: tuple, target_pos: tuple, tick: int) -> dict:
    """Calculate statistics about the current state."""
    total_on = sum(sum(row) for row in grid.cells)
    target_reached = grid.get(*target_pos) == 1

    # Check if there's a path from source to target
    # (simplified: just check if target region has signal)
    tx, ty = target_pos
    target_region_on = 0
    for dx in range(-2, 3):
        for dy in range(-2, 3):
            if grid.get(tx + dx, ty + dy) == 1:
                target_region_on += 1

    return {
        'cells_on': total_on,
        'target_reached': 'YES!' if target_reached else 'no',
        'target_region': f'{target_region_on}/25',
        'corrupted_this_tick': len(grid.corrupted),
    }


def run_demo(ticks: int = 80, corruption_rate: int = 30, strategy: str = 'targeted',
             animate: bool = True, delay: float = 0.1):
    """
    Run the robust signal propagation demo.

    Watch the signal spread from source to target while an adversary
    tries to corrupt it. The local majority rules should let the signal survive!
    """
    width, height = 50, 7
    grid = create_initial_grid(width, height)
    strength_grid = Grid(width, height, default=0)

    # Source on left, target on right
    source_pos = (2, height // 2)
    target_pos = (width - 3, height // 2)

    # Set up source
    grid.set(*source_pos, 1)
    grid.set(source_pos[0] + 1, source_pos[1], 1)
    grid.set(source_pos[0], source_pos[1] - 1, 1)
    grid.set(source_pos[0], source_pos[1] + 1, 1)

    special_cells = {
        source_pos: 'source',
        target_pos: 'target',
    }

    print("\n" + "="*60)
    print(" ROBUST SIGNAL PROPAGATION")
    print("="*60)
    print(f" Signal must travel from SOURCE (left) to TARGET (right)")
    print(f" Adversary cuts {corruption_rate // 3 + 1} vertical band(s) per tick")
    print(f" Local majority rules provide robustness - no central voting!")
    print(f" Watch the signal heal through redundancy!")
    print("="*60)
    if animate:
        print("\n Press Enter to start (Ctrl+C to stop)...")
        input()

    frames = []
    for tick in range(ticks):
        stats = get_stats(grid, source_pos, target_pos, tick)
        stats['strength_at_target'] = strength_grid.get(*target_pos)
        frame = render_frame(grid, tick, stats, special_cells)
        frames.append(frame)

        if animate:
            clear_screen()
            print(frame)
            time.sleep(delay)
        elif tick in [0, 10, 20, 30, ticks-1]:
            # Print key frames when not animating
            print(frame)

        # Adversary corrupts with vertical cuts
        if tick > 8:  # Give signal a head start
            cuts = corruption_rate // 3 + 1
            for _ in range(cuts):
                x = random.randint(5, grid.width - 5)
                for y in range(grid.height):
                    strength_grid.set(x, y, 0)
                    grid.set(x, y, 0)
                    grid.corrupted.add((x, y))

        # Update using strength-based propagation
        grid, strength_grid = update_robust_majority(grid, source_pos, tick, strength_grid)

    # Final stats
    final_stats = get_stats(grid, source_pos, target_pos, ticks)
    print("\n" + "="*60)
    print(" FINAL RESULTS")
    print("="*60)
    print(f" Target reached: {final_stats['target_reached']}")
    print(f" Final cells on: {final_stats['cells_on']}")
    print("="*60)

    return frames, grid


def run_comparison():
    """Run with different corruption rates to find the threshold."""
    print("\n" + "="*50)
    print(" CORRUPTION THRESHOLD TEST")
    print("="*50)
    print(" Testing different corruption rates to find breaking point...")
    print(" (Wire: 50 wide x 3 tall - thin enough to cut!)\n")

    for corruption_rate in [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50]:
        # Very narrow - like a wire
        grid = create_initial_grid(50, 3)
        strength_grid = Grid(50, 3, default=0)
        source_pos = (2, 1)
        target_pos = (47, 1)

        grid.set(*source_pos, 1)
        grid.set(source_pos[0] + 1, source_pos[1], 1)
        grid.set(source_pos[0], source_pos[1] - 1, 1)
        grid.set(source_pos[0], source_pos[1] + 1, 1)

        adversary = Adversary(corruptions_per_tick=corruption_rate, strategy='random')

        for tick in range(80):
            if tick > 5:
                # Targeted corruption: cut vertical bands
                # This is like an adversary trying to sever the wire
                cuts = corruption_rate // 3 + 1  # Number of cut attempts
                for _ in range(cuts):
                    x = random.randint(5, grid.width - 5)
                    # Cut the entire column
                    for y in range(grid.height):
                        strength_grid.set(x, y, 0)
                        grid.set(x, y, 0)

            grid, strength_grid = update_robust_majority(grid, source_pos, tick, strength_grid)

        target_reached = grid.get(*target_pos) == 1
        total_on = sum(sum(row) for row in grid.cells)

        status = "REACHED" if target_reached else "BLOCKED"
        print(f"  Corruption {corruption_rate:2d}/tick: {status:8s} (cells on: {total_on})")

    print("\n" + "="*50)


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description='Robust Signal Propagation CA')
    parser.add_argument('--corruption', '-c', type=int, default=2,
                        help='Corruptions per tick (default: 2)')
    parser.add_argument('--strategy', '-s', choices=['random', 'targeted', 'cluster'],
                        default='random', help='Adversary strategy')
    parser.add_argument('--ticks', '-t', type=int, default=60,
                        help='Number of ticks to run')
    parser.add_argument('--compare', action='store_true',
                        help='Run corruption threshold comparison')
    parser.add_argument('--no-animate', action='store_true',
                        help='Skip animation, just show results')

    args = parser.parse_args()

    if args.compare:
        run_comparison()
    else:
        run_demo(ticks=args.ticks, corruption_rate=args.corruption,
                 strategy=args.strategy, animate=not args.no_animate)
