"""
Competing Signals CA

Two signals (A and B) race through the same medium to reach a target.
This demonstrates the core idea from Richard Ngo's discussion: how do
copies "fight it out" when they disagree, using only local rules?

Key insight: There's no central arbiter. The signals must overpower
each other through local physics. Whoever has more "strength" or
"momentum" at a location wins that cell.
"""

from ca_utils import Grid, Adversary, render_frame, clear_screen, set_seed, COLORS
import random
import time
import sys

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')


# Cell states: 0=empty, 1=signal A, 2=signal B, 3=contested (both present)
EMPTY = 0
SIGNAL_A = 1
SIGNAL_B = 2
CONTESTED = 3

# Visualization
CHARS_MULTI = {
    EMPTY: '·',
    SIGNAL_A: '█',
    SIGNAL_B: '▓',
    CONTESTED: '▒',
}


def create_initial_grid(width: int = 50, height: int = 15) -> tuple:
    """Create grid and strength grids for both signals."""
    grid = Grid(width, height, default=EMPTY)
    strength_a = Grid(width, height, default=0)
    strength_b = Grid(width, height, default=0)
    return grid, strength_a, strength_b


def update_competing_signals(grid: Grid, strength_a: Grid, strength_b: Grid,
                             source_a: tuple, source_b: tuple) -> tuple:
    """
    Update competing signals using local rules.

    Each signal propagates using strength. When they meet, the stronger
    signal wins the contested cell. This is "fighting it out" through
    local physics - no central arbiter decides the winner.

    Rules:
    - Signals propagate from their source at max strength
    - Strength decreases slightly with distance/time
    - When A and B meet, stronger signal wins the cell
    - Ties are contested (both present but neither wins)
    """
    new_grid = grid.copy()
    new_strength_a = strength_a.copy()
    new_strength_b = strength_b.copy()

    ax, ay = source_a
    bx, by = source_b

    for y in range(grid.height):
        for x in range(grid.width):
            # Source A always emits
            if abs(x - ax) <= 1 and abs(y - ay) <= 1:
                new_grid.set(x, y, SIGNAL_A)
                new_strength_a.set(x, y, 9)
                new_strength_b.set(x, y, 0)
                continue

            # Source B always emits
            if abs(x - bx) <= 1 and abs(y - by) <= 1:
                new_grid.set(x, y, SIGNAL_B)
                new_strength_b.set(x, y, 9)
                new_strength_a.set(x, y, 0)
                continue

            # Get neighbor strengths for both signals
            neighbors_a = []
            neighbors_b = []
            for dx in [-1, 0, 1]:
                for dy in [-1, 0, 1]:
                    if dx == 0 and dy == 0:
                        continue
                    sa = strength_a.get(x + dx, y + dy)
                    sb = strength_b.get(x + dx, y + dy)
                    if sa is not None:
                        neighbors_a.append(sa)
                    if sb is not None:
                        neighbors_b.append(sb)

            if not neighbors_a:
                continue

            max_a = max(neighbors_a)
            max_b = max(neighbors_b)
            current_a = strength_a.get(x, y)
            current_b = strength_b.get(x, y)

            # Calculate new strengths (propagation with slight decay)
            new_a = 0
            new_b = 0

            # Signal A propagation
            if max_a >= 3:
                strong_a = sum(1 for s in neighbors_a if s >= 5)
                if strong_a >= 3:
                    new_a = max_a
                else:
                    new_a = max(3, max_a - 1)
            elif max_a >= 1 and current_a >= 3:
                new_a = current_a - 1

            # Signal B propagation
            if max_b >= 3:
                strong_b = sum(1 for s in neighbors_b if s >= 5)
                if strong_b >= 3:
                    new_b = max_b
                else:
                    new_b = max(3, max_b - 1)
            elif max_b >= 1 and current_b >= 3:
                new_b = current_b - 1

            # Conflict resolution: stronger signal wins
            # This is the key "local physics" that lets signals fight
            if new_a > new_b + 1:
                # A wins decisively
                new_grid.set(x, y, SIGNAL_A)
                new_strength_a.set(x, y, new_a)
                new_strength_b.set(x, y, 0)
            elif new_b > new_a + 1:
                # B wins decisively
                new_grid.set(x, y, SIGNAL_B)
                new_strength_b.set(x, y, new_b)
                new_strength_a.set(x, y, 0)
            elif new_a > 0 and new_b > 0:
                # Contested - both present, neither wins
                # Strength slightly reduced due to interference
                new_grid.set(x, y, CONTESTED)
                new_strength_a.set(x, y, max(0, new_a - 1))
                new_strength_b.set(x, y, max(0, new_b - 1))
            elif new_a > 0:
                new_grid.set(x, y, SIGNAL_A)
                new_strength_a.set(x, y, new_a)
                new_strength_b.set(x, y, 0)
            elif new_b > 0:
                new_grid.set(x, y, SIGNAL_B)
                new_strength_b.set(x, y, new_b)
                new_strength_a.set(x, y, 0)
            else:
                new_grid.set(x, y, EMPTY)
                new_strength_a.set(x, y, 0)
                new_strength_b.set(x, y, 0)

    return new_grid, new_strength_a, new_strength_b


def render_competing(grid: Grid, special_cells: dict = None, use_color: bool = True) -> str:
    """Render grid with competing signals in different colors."""
    special_cells = special_cells or {}
    lines = []

    lines.append('┌' + '─' * grid.width + '┐')

    for y in range(grid.height):
        row_chars = []
        for x in range(grid.width):
            if (x, y) in special_cells:
                char = special_cells[(x, y)]
                if use_color:
                    char = COLORS['cyan'] + char + COLORS['reset']
            else:
                val = grid.cells[y][x]
                char = CHARS_MULTI.get(val, '?')
                if use_color:
                    if val == SIGNAL_A:
                        char = COLORS['green'] + char + COLORS['reset']
                    elif val == SIGNAL_B:
                        char = COLORS['magenta'] + char + COLORS['reset']
                    elif val == CONTESTED:
                        char = COLORS['yellow'] + char + COLORS['reset']
            row_chars.append(char)
        lines.append('│' + ''.join(row_chars) + '│')

    lines.append('└' + '─' * grid.width + '┘')
    return '\n'.join(lines)


def get_stats(grid: Grid, target_pos: tuple, strength_a: Grid, strength_b: Grid) -> dict:
    """Get statistics about the race."""
    count_a = sum(1 for y in range(grid.height) for x in range(grid.width)
                  if grid.get(x, y) == SIGNAL_A)
    count_b = sum(1 for y in range(grid.height) for x in range(grid.width)
                  if grid.get(x, y) == SIGNAL_B)
    count_contested = sum(1 for y in range(grid.height) for x in range(grid.width)
                          if grid.get(x, y) == CONTESTED)

    target_state = grid.get(*target_pos)
    target_a = strength_a.get(*target_pos)
    target_b = strength_b.get(*target_pos)

    if target_state == SIGNAL_A:
        winner = "A WINS!"
    elif target_state == SIGNAL_B:
        winner = "B WINS!"
    elif target_state == CONTESTED:
        winner = "contested"
    else:
        winner = "racing..."

    return {
        'signal_A': count_a,
        'signal_B': count_b,
        'contested': count_contested,
        'target': winner,
        'strength_at_target': f'A={target_a} B={target_b}',
    }


def run_demo(head_start_a: int = 0, head_start_b: int = 0,
             ticks: int = 80, animate: bool = True, delay: float = 0.1,
             seed: int = None):
    """
    Run the competing signals demo.

    Two signals race from opposite corners to a target in the middle.
    The signal that reaches the target first (with more strength) wins.

    head_start_a/b: ticks of head start for each signal
    """
    if seed is not None:
        set_seed(seed)

    width, height = 50, 15
    grid, strength_a, strength_b = create_initial_grid(width, height)

    # A starts from left, B starts from right
    source_a = (3, height // 2)
    source_b = (width - 4, height // 2)
    target_pos = (width // 2, height // 2)

    special_cells = {
        source_a: '◉',
        source_b: '◈',
        target_pos: '◎',
    }

    print("\n" + "="*60)
    print(" COMPETING SIGNALS")
    print("="*60)
    print(f" Signal A (green █) starts from LEFT")
    print(f" Signal B (magenta ▓) starts from RIGHT")
    print(f" Target ◎ is in the CENTER")
    print(f" Contested cells shown in yellow ▒")
    print(f" Who will reach the target first?")
    if head_start_a > 0:
        print(f" Signal A has {head_start_a} tick head start")
    if head_start_b > 0:
        print(f" Signal B has {head_start_b} tick head start")
    print("="*60)

    if animate:
        print("\n Press Enter to start...")
        input()

    # Give head starts
    for _ in range(head_start_a):
        grid, strength_a, strength_b = update_competing_signals(
            grid, strength_a, strength_b, source_a, (width + 10, height + 10))  # B source off-grid

    for _ in range(head_start_b):
        grid, strength_a, strength_b = update_competing_signals(
            grid, strength_a, strength_b, (width + 10, height + 10), source_b)  # A source off-grid

    # Main race
    winner_tick = None
    frames = []

    for tick in range(ticks):
        stats = get_stats(grid, target_pos, strength_a, strength_b)

        output = []
        output.append(f"\n{'='*40}")
        output.append(f" Tick {tick}")
        output.append('='*40)
        output.append(render_competing(grid, special_cells))
        output.append("")
        for k, v in stats.items():
            output.append(f"  {k}: {v}")
        output.append("")

        frame = '\n'.join(output)
        frames.append(frame)

        if animate:
            clear_screen()
            print(frame)
            time.sleep(delay)
        elif tick in [0, 10, 20, 30, ticks-1] or 'WINS' in stats['target']:
            print(frame)

        # Check for winner
        if winner_tick is None and 'WINS' in stats['target']:
            winner_tick = tick

        # Update
        grid, strength_a, strength_b = update_competing_signals(
            grid, strength_a, strength_b, source_a, source_b)

    final_stats = get_stats(grid, target_pos, strength_a, strength_b)
    print("\n" + "="*60)
    print(" FINAL RESULTS")
    print("="*60)
    print(f" Winner: {final_stats['target']}")
    if winner_tick:
        print(f" Won at tick: {winner_tick}")
    print(f" Final territory - A: {final_stats['signal_A']}, B: {final_stats['signal_B']}")
    print("="*60)

    return frames, grid


def run_tournament(num_trials: int = 20, seed: int = None):
    """
    Run multiple races with different head starts to see fairness.

    This demonstrates how local rules resolve conflict: with equal
    starting conditions, outcomes should be symmetric.
    """
    if seed is not None:
        set_seed(seed)

    print("\n" + "="*60)
    print(" TOURNAMENT: COMPETING SIGNALS")
    print("="*60)
    print(f" Running {num_trials} races with various head starts...\n")

    results = {
        'equal': {'A': 0, 'B': 0, 'tie': 0},
        'A_head_5': {'A': 0, 'B': 0, 'tie': 0},
        'B_head_5': {'A': 0, 'B': 0, 'tie': 0},
    }

    for trial in range(num_trials):
        for scenario in ['equal', 'A_head_5', 'B_head_5']:
            width, height = 50, 15
            grid, strength_a, strength_b = create_initial_grid(width, height)
            source_a = (3, height // 2)
            source_b = (width - 4, height // 2)
            target_pos = (width // 2, height // 2)

            head_a = 5 if scenario == 'A_head_5' else 0
            head_b = 5 if scenario == 'B_head_5' else 0

            # Head starts
            for _ in range(head_a):
                grid, strength_a, strength_b = update_competing_signals(
                    grid, strength_a, strength_b, source_a, (999, 999))
            for _ in range(head_b):
                grid, strength_a, strength_b = update_competing_signals(
                    grid, strength_a, strength_b, (999, 999), source_b)

            # Race
            for _ in range(80):
                grid, strength_a, strength_b = update_competing_signals(
                    grid, strength_a, strength_b, source_a, source_b)

            target_state = grid.get(*target_pos)
            if target_state == SIGNAL_A:
                results[scenario]['A'] += 1
            elif target_state == SIGNAL_B:
                results[scenario]['B'] += 1
            else:
                results[scenario]['tie'] += 1

    print(" Results:")
    print(f"   Equal start:    A wins {results['equal']['A']:2d}, B wins {results['equal']['B']:2d}, tie {results['equal']['tie']:2d}")
    print(f"   A head start 5: A wins {results['A_head_5']['A']:2d}, B wins {results['A_head_5']['B']:2d}, tie {results['A_head_5']['tie']:2d}")
    print(f"   B head start 5: A wins {results['B_head_5']['A']:2d}, B wins {results['B_head_5']['B']:2d}, tie {results['B_head_5']['tie']:2d}")

    print("\n Interpretation:")
    if results['equal']['A'] == results['equal']['B']:
        print("   - Equal starts produce symmetric results (fair!)")
    else:
        print("   - Some asymmetry even with equal starts (geometry effect)")

    a_advantage = results['A_head_5']['A'] - results['B_head_5']['A']
    print(f"   - Head start advantage: ~{abs(a_advantage)} wins swing")
    print("="*60)


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description='Competing Signals CA')
    parser.add_argument('--head-a', type=int, default=0,
                        help='Head start ticks for signal A')
    parser.add_argument('--head-b', type=int, default=0,
                        help='Head start ticks for signal B')
    parser.add_argument('--ticks', '-t', type=int, default=80,
                        help='Number of ticks')
    parser.add_argument('--tournament', action='store_true',
                        help='Run tournament with multiple trials')
    parser.add_argument('--no-animate', action='store_true',
                        help='Skip animation')
    parser.add_argument('--seed', '-s', type=int, default=None,
                        help='Random seed for reproducibility')

    args = parser.parse_args()

    if args.tournament:
        run_tournament(seed=args.seed)
    else:
        run_demo(head_start_a=args.head_a, head_start_b=args.head_b,
                 ticks=args.ticks, animate=not args.no_animate, seed=args.seed)
