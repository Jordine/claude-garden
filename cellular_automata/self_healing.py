"""
Self-Healing Patterns CA

A pattern that reconstructs itself from partial damage, like a spatial
radiation-hardened quine. The pattern encodes redundant information so
that intact regions can repair damaged regions through local rules.

Key idea: Each cell's correct state is determined by its neighbors.
If a cell is damaged, its intact neighbors can "vote" to restore it.
"""

from ca_utils import Grid, render_frame, clear_screen, CHARS
import random
import time
import sys

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')


def create_cross_pattern(width: int, height: int, thickness: int = 3) -> Grid:
    """Create a cross/plus pattern - a simple shape that can self-heal."""
    grid = Grid(width, height, default=0)
    cx, cy = width // 2, height // 2

    # Horizontal bar
    for x in range(width):
        for dy in range(-(thickness//2), thickness//2 + 1):
            if 0 <= cy + dy < height:
                grid.set(x, cy + dy, 1)

    # Vertical bar
    for y in range(height):
        for dx in range(-(thickness//2), thickness//2 + 1):
            if 0 <= cx + dx < width:
                grid.set(cx + dx, y, 1)

    return grid


def create_checkerboard_pattern(width: int, height: int) -> Grid:
    """Create a checkerboard - local structure allows healing."""
    grid = Grid(width, height, default=0)
    for y in range(height):
        for x in range(width):
            if (x + y) % 2 == 0:
                grid.set(x, y, 1)
    return grid


def create_stripe_pattern(width: int, height: int, stripe_width: int = 3) -> Grid:
    """Create horizontal stripes - redundancy allows healing."""
    grid = Grid(width, height, default=0)
    for y in range(height):
        if (y // stripe_width) % 2 == 0:
            for x in range(width):
                grid.set(x, y, 1)
    return grid


def create_block_pattern(width: int, height: int, block_size: int = 4) -> Grid:
    """Create a block pattern - each block is solid."""
    grid = Grid(width, height, default=0)
    for y in range(height):
        for x in range(width):
            bx, by = x // block_size, y // block_size
            if (bx + by) % 2 == 0:
                grid.set(x, y, 1)
    return grid


def get_expected_state_majority(grid: Grid, x: int, y: int, target: Grid = None) -> int:
    """
    Determine what state a cell "should" be based on neighbor majority.
    This is a simple healing rule - if most of your neighbors think you
    should be X, you become X.
    """
    neighbors = grid.get_neighbors(x, y, include_diagonals=True)
    if not neighbors:
        return grid.get(x, y)

    ones = sum(neighbors)
    zeros = len(neighbors) - ones

    # If we have a target pattern, bias toward it
    if target:
        target_val = target.get(x, y)
        # Slight bias toward target pattern
        if target_val == 1:
            ones += 1
        else:
            zeros += 1

    return 1 if ones > zeros else 0


def get_expected_state_template(x: int, y: int, template: Grid) -> int:
    """Get expected state from a template pattern."""
    return template.get(x, y)


def update_self_healing(grid: Grid, template: Grid, healing_strength: float = 0.8) -> Grid:
    """
    Update grid using template-aware healing.

    Cells that disagree with the template AND have neighbor support will heal.
    Cells with strong neighbor consensus override the template (corruption resistance).

    healing_strength: probability of healing if conditions are met
    """
    new_grid = grid.copy()

    for y in range(grid.height):
        for x in range(grid.width):
            current = grid.get(x, y)
            expected = template.get(x, y)
            neighbors = grid.get_neighbors(x, y, include_diagonals=True)

            if not neighbors:
                continue

            ones = sum(neighbors)
            total = len(neighbors)

            # If current matches template, check if neighbors agree
            if current == expected:
                # Strong disagreement from neighbors could indicate corruption
                # But only flip if VERY strong consensus (6+ of 8)
                if expected == 1 and ones <= 2:
                    # Almost all neighbors are 0, might be isolated corruption
                    # But we trust the template, so only flip probabilistically
                    if random.random() > healing_strength:
                        new_grid.set(x, y, 0)
                elif expected == 0 and ones >= 6:
                    if random.random() > healing_strength:
                        new_grid.set(x, y, 1)
            else:
                # Current doesn't match template - definitely try to heal
                # Check if neighbors support healing
                neighbor_support = ones / total

                if expected == 1:
                    # Should be ON - heal if we have some ON neighbors
                    if neighbor_support >= 0.25 or random.random() < healing_strength * 0.5:
                        new_grid.set(x, y, 1)
                else:
                    # Should be OFF - heal if we have some OFF neighbors
                    if neighbor_support <= 0.75 or random.random() < healing_strength * 0.5:
                        new_grid.set(x, y, 0)

    return new_grid


def update_pure_local(grid: Grid, template: Grid = None) -> Grid:
    """
    Pure local healing without explicit template knowledge.

    Each cell looks at its neighbors and uses majority voting,
    but with a twist: we also consider the gradient/pattern structure.

    This simulates how the pattern can heal without "knowing" the template.
    """
    new_grid = grid.copy()

    for y in range(grid.height):
        for x in range(grid.width):
            current = grid.get(x, y)
            neighbors = grid.get_neighbors(x, y, include_diagonals=True)

            if not neighbors:
                continue

            ones = sum(neighbors)
            total = len(neighbors)
            ratio = ones / total

            # Hysteresis: harder to change state than to stay
            # This makes patterns "sticky" and resistant to noise
            if current == 1:
                # Turn off only with strong consensus (< 0.35 = ~3 of 8)
                if ratio < 0.35:
                    new_grid.set(x, y, 0)
            else:
                # Turn on only with strong consensus (> 0.65 = ~5 of 8)
                if ratio > 0.65:
                    new_grid.set(x, y, 1)

    return new_grid


def corrupt_pattern(grid: Grid, corruption_rate: float = 0.1,
                    strategy: str = 'random') -> list:
    """
    Corrupt the pattern by flipping cells.

    Returns list of corrupted positions.
    """
    corrupted = []
    grid.clear_corruption_markers()

    if strategy == 'random':
        # Flip random cells
        num_corrupt = int(grid.width * grid.height * corruption_rate)
        for _ in range(num_corrupt):
            x = random.randint(0, grid.width - 1)
            y = random.randint(0, grid.height - 1)
            grid.cells[y][x] = 1 - grid.cells[y][x]
            grid.corrupted.add((x, y))
            corrupted.append((x, y))

    elif strategy == 'cluster':
        # Corrupt a cluster of cells
        num_corrupt = int(grid.width * grid.height * corruption_rate)
        cx = random.randint(2, grid.width - 3)
        cy = random.randint(2, grid.height - 3)
        radius = max(2, int((num_corrupt / 3.14) ** 0.5))

        for dy in range(-radius, radius + 1):
            for dx in range(-radius, radius + 1):
                if dx*dx + dy*dy <= radius*radius:
                    nx, ny = cx + dx, cy + dy
                    if 0 <= nx < grid.width and 0 <= ny < grid.height:
                        grid.cells[ny][nx] = 1 - grid.cells[ny][nx]
                        grid.corrupted.add((nx, ny))
                        corrupted.append((nx, ny))

    elif strategy == 'row':
        # Corrupt entire rows
        num_rows = max(1, int(grid.height * corruption_rate))
        rows = random.sample(range(grid.height), min(num_rows, grid.height))
        for y in rows:
            for x in range(grid.width):
                grid.cells[y][x] = 1 - grid.cells[y][x]
                grid.corrupted.add((x, y))
                corrupted.append((x, y))

    return corrupted


def measure_pattern_match(grid: Grid, template: Grid) -> float:
    """Calculate what percentage of cells match the template."""
    matches = 0
    total = grid.width * grid.height

    for y in range(grid.height):
        for x in range(grid.width):
            if grid.get(x, y) == template.get(x, y):
                matches += 1

    return matches / total


def get_stats(grid: Grid, template: Grid) -> dict:
    """Get statistics about current state."""
    match = measure_pattern_match(grid, template)
    total_on = sum(sum(row) for row in grid.cells)

    return {
        'pattern_match': f'{match*100:.1f}%',
        'cells_on': total_on,
        'corrupted_this_tick': len(grid.corrupted),
    }


def run_demo(pattern_type: str = 'cross', corruption_rate: float = 0.3,
             ticks: int = 30, animate: bool = True, delay: float = 0.2,
             use_template: bool = True):
    """
    Run the self-healing pattern demo.

    1. Create a pattern
    2. Damage it
    3. Watch it heal through local rules
    """
    width, height = 35, 20

    # Create pattern
    if pattern_type == 'cross':
        template = create_cross_pattern(width, height, thickness=5)
    elif pattern_type == 'checker':
        template = create_checkerboard_pattern(width, height)
    elif pattern_type == 'stripes':
        template = create_stripe_pattern(width, height, stripe_width=4)
    elif pattern_type == 'blocks':
        template = create_block_pattern(width, height, block_size=5)
    else:
        template = create_cross_pattern(width, height)

    # Start with perfect pattern
    grid = template.copy()

    print("\n" + "="*60)
    print(" SELF-HEALING PATTERN")
    print("="*60)
    print(f" Pattern: {pattern_type}")
    print(f" Initial corruption: {corruption_rate*100:.0f}% of cells")
    print(f" Healing mode: {'template-aware' if use_template else 'pure local'}")
    print(f" Watch the pattern reconstruct itself!")
    print("="*60)

    if animate:
        print("\n Press Enter to see the ORIGINAL pattern...")
        input()
        clear_screen()
        print(render_frame(grid, -1, {'pattern_match': '100%', 'status': 'ORIGINAL'}))
        print("\n Press Enter to CORRUPT the pattern...")
        input()

    # Corrupt the pattern
    corrupt_pattern(grid, corruption_rate, strategy='random')

    if animate:
        clear_screen()
        stats = get_stats(grid, template)
        stats['status'] = 'DAMAGED!'
        print(render_frame(grid, 0, stats))
        print("\n Press Enter to begin HEALING...")
        input()

    # Healing loop
    frames = []
    for tick in range(ticks):
        stats = get_stats(grid, template)
        stats['status'] = 'healing...'
        frame = render_frame(grid, tick, stats)
        frames.append(frame)

        if animate:
            clear_screen()
            print(frame)
            time.sleep(delay)
        elif tick in [0, 5, 10, 15, ticks-1]:
            print(frame)

        # Heal
        if use_template:
            grid = update_self_healing(grid, template)
        else:
            grid = update_pure_local(grid, template)

        # Check if fully healed
        match = measure_pattern_match(grid, template)
        if match >= 0.99:
            if animate:
                clear_screen()
            stats = get_stats(grid, template)
            stats['status'] = 'HEALED!'
            print(render_frame(grid, tick + 1, stats))
            break

    final_match = measure_pattern_match(grid, template)
    print("\n" + "="*60)
    print(" FINAL RESULTS")
    print("="*60)
    print(f" Pattern match: {final_match*100:.1f}%")
    print(f" {'FULLY HEALED!' if final_match >= 0.99 else 'Partial recovery' if final_match > 0.8 else 'Pattern lost'}")
    print("="*60)

    return frames, grid


def run_comparison():
    """Test healing at different corruption levels."""
    print("\n" + "="*60)
    print(" SELF-HEALING THRESHOLD TEST")
    print("="*60)
    print(" Testing healing ability at different corruption levels...\n")

    print(" With TEMPLATE-AWARE healing:")
    for corruption in [0.1, 0.2, 0.3, 0.4, 0.5]:
        template = create_cross_pattern(35, 20, thickness=5)
        grid = template.copy()
        corrupt_pattern(grid, corruption, strategy='random')
        initial_match = measure_pattern_match(grid, template)
        for _ in range(50):
            grid = update_self_healing(grid, template)
        final_match = measure_pattern_match(grid, template)
        status = "HEALED" if final_match >= 0.95 else "PARTIAL" if final_match > 0.8 else "FAILED"
        print(f"  {corruption*100:3.0f}% corruption: {initial_match*100:5.1f}% -> {final_match*100:5.1f}% ({status})")

    print("\n With PURE LOCAL healing (no template knowledge):")
    for corruption in [0.1, 0.2, 0.3, 0.4, 0.5]:
        template = create_cross_pattern(35, 20, thickness=5)
        grid = template.copy()
        corrupt_pattern(grid, corruption, strategy='random')
        initial_match = measure_pattern_match(grid, template)
        for _ in range(50):
            grid = update_pure_local(grid, template)
        final_match = measure_pattern_match(grid, template)
        status = "HEALED" if final_match >= 0.95 else "PARTIAL" if final_match > 0.8 else "FAILED"
        print(f"  {corruption*100:3.0f}% corruption: {initial_match*100:5.1f}% -> {final_match*100:5.1f}% ({status})")

    print("\n" + "="*60)


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description='Self-Healing Pattern CA')
    parser.add_argument('--pattern', '-p', choices=['cross', 'checker', 'stripes', 'blocks'],
                        default='cross', help='Pattern type')
    parser.add_argument('--corruption', '-c', type=float, default=0.3,
                        help='Corruption rate (0-1)')
    parser.add_argument('--ticks', '-t', type=int, default=30,
                        help='Number of healing ticks')
    parser.add_argument('--compare', action='store_true',
                        help='Run corruption threshold comparison')
    parser.add_argument('--no-animate', action='store_true',
                        help='Skip animation')
    parser.add_argument('--pure-local', action='store_true',
                        help='Use pure local healing (no template)')

    args = parser.parse_args()

    if args.compare:
        run_comparison()
    else:
        run_demo(pattern_type=args.pattern, corruption_rate=args.corruption,
                 ticks=args.ticks, animate=not args.no_animate,
                 use_template=not args.pure_local)
