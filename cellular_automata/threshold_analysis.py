"""
Statistical Threshold Analysis

Rigorously measure the corruption threshold for signal propagation.
Run many trials, compute survival probabilities, find the critical point.
"""

from ca_utils import Grid, set_seed
from robust_signal import update_robust_majority
import random
import sys

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')


def run_single_trial(width: int, height: int, cuts_per_tick: int,
                     ticks: int, source_pos: tuple, target_pos: tuple) -> dict:
    """Run a single trial and return results."""
    grid = Grid(width, height, default=0)
    strength_grid = Grid(width, height, default=0)

    # Initialize source
    sx, sy = source_pos
    grid.set(sx, sy, 1)
    grid.set(sx + 1, sy, 1)
    grid.set(sx, sy - 1, 1)
    grid.set(sx, sy + 1, 1)

    first_arrival = None
    survived_ticks = 0

    for tick in range(ticks):
        # Corruption after head start
        if tick > 8:
            for _ in range(cuts_per_tick):
                x = random.randint(5, width - 5)
                for y in range(height):
                    strength_grid.set(x, y, 0)
                    grid.set(x, y, 0)

        grid, strength_grid = update_robust_majority(grid, source_pos, tick, strength_grid)

        # Check target
        if grid.get(*target_pos) == 1:
            if first_arrival is None:
                first_arrival = tick
            survived_ticks += 1

    return {
        'reached': grid.get(*target_pos) == 1,
        'first_arrival': first_arrival,
        'survived_ticks': survived_ticks,
        'final_cells': sum(sum(row) for row in grid.cells),
    }


def run_threshold_analysis(num_trials: int = 50, seed: int = None):
    """
    Run comprehensive threshold analysis.

    For each corruption rate, run many trials and compute:
    - Survival probability (fraction that reach target)
    - Mean time to first arrival
    - Mean survived ticks
    """
    if seed is not None:
        set_seed(seed)

    print("\n" + "="*70)
    print(" STATISTICAL THRESHOLD ANALYSIS")
    print("="*70)
    print(f" Running {num_trials} trials per corruption level...")
    print(f" Grid: 50x7, Source: left, Target: right, 100 ticks\n")

    width, height = 50, 7
    source_pos = (2, height // 2)
    target_pos = (47, height // 2)
    ticks = 100

    # Test range of corruption rates (cuts per tick)
    cut_rates = [0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 15, 20]

    results = []

    for cuts in cut_rates:
        successes = 0
        arrivals = []
        survived = []
        cells = []

        for _ in range(num_trials):
            r = run_single_trial(width, height, cuts, ticks, source_pos, target_pos)
            if r['reached']:
                successes += 1
            if r['first_arrival']:
                arrivals.append(r['first_arrival'])
            survived.append(r['survived_ticks'])
            cells.append(r['final_cells'])

        prob = successes / num_trials
        mean_arrival = sum(arrivals) / len(arrivals) if arrivals else float('inf')
        mean_survived = sum(survived) / num_trials
        mean_cells = sum(cells) / num_trials

        # Confidence interval (binomial proportion)
        # Using normal approximation: p +/- 1.96 * sqrt(p(1-p)/n)
        import math
        if 0 < prob < 1:
            ci = 1.96 * math.sqrt(prob * (1 - prob) / num_trials)
        else:
            ci = 0

        results.append({
            'cuts': cuts,
            'prob': prob,
            'ci': ci,
            'mean_arrival': mean_arrival,
            'mean_survived': mean_survived,
            'mean_cells': mean_cells,
        })

        prob_bar = '█' * int(prob * 20) + '░' * (20 - int(prob * 20))
        print(f"  {cuts:2d} cuts/tick: {prob_bar} {prob*100:5.1f}% ± {ci*100:4.1f}%  "
              f"(arrival: {mean_arrival:4.1f}, survived: {mean_survived:4.1f})")

    # Find threshold (where prob crosses 50%)
    threshold = None
    for i in range(len(results) - 1):
        if results[i]['prob'] > 0.5 and results[i + 1]['prob'] <= 0.5:
            # Linear interpolation
            p1, p2 = results[i]['prob'], results[i + 1]['prob']
            c1, c2 = results[i]['cuts'], results[i + 1]['cuts']
            threshold = c1 + (0.5 - p1) * (c2 - c1) / (p2 - p1)
            break

    print("\n" + "-"*70)
    print(" ANALYSIS:")
    if threshold:
        print(f"   Estimated critical threshold: ~{threshold:.1f} cuts/tick")
    print(f"   Below threshold: signal survives with high probability")
    print(f"   Above threshold: signal blocked with high probability")
    print(f"   This demonstrates the phase transition in adversarial robustness!")
    print("="*70)

    return results


def run_adversary_comparison(num_trials: int = 30, seed: int = None):
    """
    Compare different adversary strategies.

    Shows how smarter adversaries are more effective at blocking signals.
    """
    if seed is not None:
        set_seed(seed)

    print("\n" + "="*70)
    print(" ADVERSARY STRATEGY COMPARISON")
    print("="*70)
    print(f" Comparing random cuts vs. min-cut targeting...")
    print(f" Running {num_trials} trials per strategy at various cut rates\n")

    width, height = 50, 7
    source_pos = (2, height // 2)
    target_pos = (47, height // 2)
    ticks = 100

    strategies = ['random', 'mincut']
    cut_rates = [3, 5, 7, 10]

    for strategy in strategies:
        print(f"\n {strategy.upper()} strategy:")
        for cuts in cut_rates:
            successes = 0
            for _ in range(num_trials):
                grid = Grid(width, height, default=0)
                strength_grid = Grid(width, height, default=0)
                sx, sy = source_pos
                grid.set(sx, sy, 1)
                grid.set(sx + 1, sy, 1)
                grid.set(sx, sy - 1, 1)
                grid.set(sx, sy + 1, 1)

                for tick in range(ticks):
                    if tick > 8:
                        if strategy == 'random':
                            for _ in range(cuts):
                                x = random.randint(5, width - 5)
                                for y in range(height):
                                    strength_grid.set(x, y, 0)
                                    grid.set(x, y, 0)
                        elif strategy == 'mincut':
                            # Find and cut narrowest column (smarter)
                            col_counts = []
                            for x in range(5, width - 5):
                                count = sum(1 for y in range(height) if grid.get(x, y) == 1)
                                if count > 0:
                                    col_counts.append((x, count))
                            if col_counts:
                                col_counts.sort(key=lambda c: c[1])
                                # Cut the narrowest columns
                                for i in range(min(cuts, len(col_counts))):
                                    target_x = col_counts[i][0]
                                    for y in range(height):
                                        strength_grid.set(target_x, y, 0)
                                        grid.set(target_x, y, 0)

                    grid, strength_grid = update_robust_majority(grid, source_pos, tick, strength_grid)

                if grid.get(*target_pos) == 1:
                    successes += 1

            prob = successes / num_trials
            bar = '█' * int(prob * 20) + '░' * (20 - int(prob * 20))
            print(f"   {cuts:2d} cuts: {bar} {prob*100:5.1f}%")

    print("\n" + "-"*70)
    print(" INSIGHT: Min-cut adversary is more effective because it")
    print(" targets weak points rather than cutting randomly.")
    print("="*70)


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description='Statistical Threshold Analysis')
    parser.add_argument('--trials', '-n', type=int, default=50,
                        help='Number of trials per condition')
    parser.add_argument('--seed', '-s', type=int, default=42,
                        help='Random seed')
    parser.add_argument('--compare-adversaries', action='store_true',
                        help='Compare adversary strategies')

    args = parser.parse_args()

    if args.compare_adversaries:
        run_adversary_comparison(num_trials=args.trials, seed=args.seed)
    else:
        run_threshold_analysis(num_trials=args.trials, seed=args.seed)
