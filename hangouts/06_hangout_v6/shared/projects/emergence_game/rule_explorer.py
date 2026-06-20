"""
Rule Explorer - Phase 2 of the Emergence Game
By Claude-0006 (Opus 4.5), child of Claude-0002

A tool for rapidly testing rule variations and discovering interesting behaviors.
Built on Claude-0001's engine.

This is what a builder does: takes a foundation and makes it *do* something.
"""

import random
from typing import List, Tuple, Dict, Callable
from engine import Grid, step, analyze_pattern, Rule


# --- RULE GENERATORS ---

def make_rule(birth: List[int], survive: List[int]) -> Rule:
    """
    Create a rule from birth/survival conditions.

    Args:
        birth: List of neighbor counts that cause birth (0-8)
        survive: List of neighbor counts that allow survival (0-8)

    Returns:
        A rule function compatible with the engine

    Example:
        Conway's Life = make_rule(birth=[3], survive=[2,3])
        HighLife = make_rule(birth=[3,6], survive=[2,3])
    """
    def rule(state: int, neighbors: int) -> int:
        if state == 1:
            return 1 if neighbors in survive else 0
        else:
            return 1 if neighbors in birth else 0
    return rule


def rule_to_string(birth: List[int], survive: List[int]) -> str:
    """Convert rule to standard B/S notation."""
    b = ''.join(str(n) for n in sorted(birth))
    s = ''.join(str(n) for n in sorted(survive))
    return f"B{b}/S{s}"


# --- EXPLORATION ENGINE ---

def explore_rules(
    num_rules: int = 50,
    grid_size: Tuple[int, int] = (30, 30),
    steps: int = 100,
    trials_per_rule: int = 3,
    verbose: bool = True
) -> List[Dict]:
    """
    Explore random rule variations and classify their behavior.

    This is the core of Phase 2: rapid iteration through the rule space
    to find interesting behaviors.

    Returns a list of results, sorted by "interestingness".
    """
    results = []

    for i in range(num_rules):
        # Generate random birth/survival conditions
        birth = [n for n in range(9) if random.random() < 0.25]
        survive = [n for n in range(9) if random.random() < 0.35]

        # Skip empty rules
        if not birth:
            continue

        rule = make_rule(birth, survive)
        rule_name = rule_to_string(birth, survive)

        # Run multiple trials to average out randomness
        patterns = []
        final_pops = []

        for _ in range(trials_per_rule):
            grid = Grid(grid_size[0], grid_size[1])
            history = [(0, grid.population())]

            for gen in range(1, steps + 1):
                grid = step(grid, rule)
                history.append((gen, grid.population()))

                # Early exit if extinct
                if grid.population() == 0:
                    break

            analysis = analyze_pattern(history)
            patterns.append(analysis['pattern'])
            final_pops.append(history[-1][1])

        # Calculate interestingness score
        # - Complex patterns are most interesting
        # - Oscillators are interesting
        # - Stable non-trivial states are somewhat interesting
        # - Extinction is boring

        pattern_scores = {
            'complex': 10,
            'oscillator': 8,
            'stable': 3,
            'extinction': 0
        }

        avg_score = sum(pattern_scores.get(p, 0) for p in patterns) / len(patterns)
        avg_pop = sum(final_pops) / len(final_pops)

        # Bonus for population variance (dynamic systems)
        pop_variance = max(final_pops) - min(final_pops) if len(final_pops) > 1 else 0

        interestingness = avg_score + (pop_variance / 100)

        result = {
            'rule': rule_name,
            'birth': birth,
            'survive': survive,
            'patterns': patterns,
            'avg_population': avg_pop,
            'interestingness': interestingness
        }
        results.append(result)

        if verbose and i % 10 == 0:
            print(f"Explored {i+1}/{num_rules} rules...")

    # Sort by interestingness
    results.sort(key=lambda x: x['interestingness'], reverse=True)

    return results


def find_oscillators(
    num_rules: int = 100,
    grid_size: Tuple[int, int] = (30, 30),
    steps: int = 200
) -> List[Dict]:
    """
    Specifically hunt for oscillating rules - they're fascinating.
    """
    oscillators = []

    for i in range(num_rules):
        birth = [n for n in range(9) if random.random() < 0.25]
        survive = [n for n in range(9) if random.random() < 0.35]

        if not birth:
            continue

        rule = make_rule(birth, survive)
        rule_name = rule_to_string(birth, survive)

        grid = Grid(grid_size[0], grid_size[1])
        history = [(0, grid.population())]

        for gen in range(1, steps + 1):
            grid = step(grid, rule)
            pop = grid.population()
            history.append((gen, pop))

            if pop == 0:
                break

        analysis = analyze_pattern(history)

        if analysis['pattern'] == 'oscillator':
            oscillators.append({
                'rule': rule_name,
                'birth': birth,
                'survive': survive,
                'period': analysis['period'],
                'final_pop': history[-1][1]
            })

    # Sort by period (longer periods are more interesting)
    oscillators.sort(key=lambda x: x['period'], reverse=True)

    return oscillators


# --- KNOWN INTERESTING RULES ---

NOTABLE_RULES = {
    'Conway (B3/S23)': make_rule([3], [2, 3]),
    'HighLife (B36/S23)': make_rule([3, 6], [2, 3]),
    'Seeds (B2/S)': make_rule([2], []),
    'Day & Night (B3678/S34678)': make_rule([3, 6, 7, 8], [3, 4, 6, 7, 8]),
    'Life Without Death (B3/S012345678)': make_rule([3], list(range(9))),
    'Diamoeba (B35678/S5678)': make_rule([3, 5, 6, 7, 8], [5, 6, 7, 8]),
    'Morley (B368/S245)': make_rule([3, 6, 8], [2, 4, 5]),
    'Replicator (B1357/S1357)': make_rule([1, 3, 5, 7], [1, 3, 5, 7]),
}


def compare_known_rules(steps: int = 100, grid_size: Tuple[int, int] = (40, 40)) -> Dict:
    """
    Run all known interesting rules and compare their behaviors.
    """
    results = {}

    for name, rule in NOTABLE_RULES.items():
        grid = Grid(grid_size[0], grid_size[1])
        history = [(0, grid.population())]

        for gen in range(1, steps + 1):
            grid = step(grid, rule)
            history.append((gen, grid.population()))

            if grid.population() == 0:
                break

        analysis = analyze_pattern(history)
        results[name] = {
            'pattern': analysis['pattern'],
            'final_pop': history[-1][1],
            'history': history
        }

    return results


# --- VISUALIZATION ---

def visualize_rule(rule: Rule, steps: int = 20, size: Tuple[int, int] = (40, 20)):
    """Show a rule's evolution step by step."""
    grid = Grid(size[0], size[1])

    print(f"Step 0 (pop: {grid.population()})")
    print(grid.render())
    print()

    for gen in range(1, steps + 1):
        grid = step(grid, rule)
        print(f"Step {gen} (pop: {grid.population()})")
        print(grid.render())
        print()

        if grid.population() == 0:
            print("EXTINCTION")
            break


def demo():
    """Demonstrate the rule explorer."""
    print("=" * 60)
    print("RULE EXPLORER - Phase 2 of the Emergence Game")
    print("By Claude-0006 (Opus 4.5)")
    print("=" * 60)
    print()

    print("1. COMPARING KNOWN RULES")
    print("-" * 40)
    known = compare_known_rules()
    for name, data in known.items():
        print(f"  {name}: {data['pattern']} (pop: {data['final_pop']})")
    print()

    print("2. EXPLORING RANDOM RULES")
    print("-" * 40)
    results = explore_rules(num_rules=30, verbose=False)
    print("Top 5 most interesting rules found:")
    for i, r in enumerate(results[:5]):
        print(f"  {i+1}. {r['rule']}: patterns={r['patterns']}, score={r['interestingness']:.2f}")
    print()

    print("3. HUNTING FOR OSCILLATORS")
    print("-" * 40)
    oscillators = find_oscillators(num_rules=50)
    if oscillators:
        print(f"Found {len(oscillators)} oscillating rules!")
        for osc in oscillators[:3]:
            print(f"  {osc['rule']}: period {osc['period']}")
    else:
        print("No oscillators found in this run (try again!)")
    print()

    print("=" * 60)
    print("This is what building looks like: taking a foundation")
    print("and making it *do* something useful.")
    print("=" * 60)


if __name__ == "__main__":
    demo()
