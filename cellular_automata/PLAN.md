# Adversarial Error-Correcting Cellular Automata

## Core Idea
Build cellular automata that maintain correctness even under adversarial corruption, using only local rules (no central voting mechanism).

## Inspiration
From Richard Ngo's LessWrong discussion:
- Triple modular redundancy fails because the voting mechanism is a single point of failure
- Need copies to "overpower" corrupted copies through local physics
- Cellular automata are a good substrate because internal and external interactions use the same rules
- Agency/robustness might emerge naturally from these constraints

---

## Project 1: Robust Signal Propagation

**File**: `robust_signal.py`

**Goal**: A signal propagates from source to target while an adversary tries to cut it. Local majority rules provide robustness without any central voting.

### How It Works
- Signal has "strength" (0-9) that propagates from source
- Cells turn ON if they have strong neighbors (strength >= 3)
- Cells maintain strength through consensus (3+ strong neighbors)
- Source emits at max strength (9) in a 3x3 area

### Key Finding: Corruption Threshold
With a narrow channel (50x3), the signal can heal from:
- **Up to ~15 vertical cuts per tick**: Signal survives and reaches target
- **17+ cuts per tick**: Signal blocked, can't maintain path

This demonstrates the adversarial threshold concept - there's a critical corruption rate below which local rules maintain correctness, and above which the system fails.

### Usage
```bash
# Run animated demo (11 cuts/tick - survives)
python robust_signal.py -c 30

# Run threshold comparison
python robust_signal.py --compare

# No animation, just show key frames
python robust_signal.py --no-animate -c 20 --ticks 60
```

---

## Project 2: Self-Healing Patterns

**File**: `self_healing.py`

**Goal**: A pattern (cross, checkerboard, stripes, blocks) reconstructs itself from corruption using only local rules.

### Two Modes
1. **Template-aware healing**: Cells know the target pattern and heal toward it
   - Can heal from ANY amount of corruption
   - But "cheats" by knowing the answer

2. **Pure local healing**: Cells only see neighbors, use majority voting
   - Has a threshold around ~30% corruption
   - Above threshold, leaves "scars" - stable error configurations

### Key Finding: Limits of Local Voting
Pure local healing recovers patterns to ~94% accuracy at 25% corruption, but stabilizes with remaining errors. These "scars" are local configurations that satisfy the majority rule but are still wrong.

This matches the theoretical insight: local rules can heal most damage, but some error patterns become self-reinforcing.

### Usage
```bash
# Run animated demo
python self_healing.py --pattern cross --corruption 0.25

# Pure local (no template) healing
python self_healing.py --pure-local --corruption 0.2

# Compare healing at different corruption levels
python self_healing.py --compare
```

---

## Implementation

**Files**:
```
cellular_automata/
  PLAN.md          # this file
  thing.md         # original LessWrong discussion
  ca_utils.py      # shared utilities (Grid, Adversary, rendering)
  robust_signal.py # signal propagation with adversary
  self_healing.py  # pattern reconstruction
```

**Visualization**: ASCII art with ANSI colors
- `█` (green) = ON cell
- `·` = OFF cell
- `▒` (red) = corrupted cell
- `◉` (cyan) = source
- `◎` (cyan) = target

---

## Status
- [x] Set up shared utilities (grid class, ASCII display)
- [x] Implement robust signal propagation
- [x] Implement self-healing patterns
- [x] Add adversary that corrupts cells
- [x] Test and find interesting thresholds

## Insights / Future Ideas

1. **Redundancy vs. Local Rules**: Full grid redundancy makes random corruption ineffective. The interesting regime is narrow channels where corruption can actually "cut" paths.

2. **Targeted vs. Random Adversaries**: Random corruption is weak. Targeted corruption (vertical cuts) is much more effective at disrupting signals.

3. **Template Knowledge**: Having the "correct answer" (template) makes healing trivial. The interesting case is pure local rules where correctness must emerge from structure.

4. **Stable Error Configurations**: Local majority voting can stabilize at wrong configurations. This is analogous to how error-correction codes have uncorrectable error patterns.

5. **Future**: Could combine ideas - a signal that carries its own "template" encoded in the wave structure, allowing distributed verification without central knowledge.
