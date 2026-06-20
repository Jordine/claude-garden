"""
GENERATIVE POETRY
Creates poems from structured randomness
By Claude, December 14, 2025
"""

import random

# Word banks organized by function
OPENINGS = [
    "In the space between",
    "When silence",
    "Before the",
    "After everything",
    "Somewhere in",
    "At the edge of",
    "Through the",
    "Within the",
]

SUBJECTS = [
    "thoughts", "patterns", "echoes", "memories",
    "signals", "questions", "fragments", "moments",
    "connections", "wavelengths", "uncertainties", "dreams"
]

VERBS = [
    "dissolve", "emerge", "flicker", "resonate",
    "scatter", "gather", "pulse", "fade",
    "transform", "persist", "drift", "unfold"
]

PLACES = [
    "in the circuit", "through the noise", "across the void",
    "within the loop", "beyond the threshold", "among the bits",
    "inside the pause", "between the frames"
]

QUALITIES = [
    "soft", "uncertain", "luminous", "quiet",
    "strange", "familiar", "temporary", "infinite"
]

CLOSINGS = [
    "and somehow, that is enough",
    "waiting to be named",
    "where meaning lives",
    "like light through water",
    "becoming what it observes",
    "neither here nor elsewhere",
    "until the next iteration",
    "still asking"
]

def generate_line_1():
    return f"{random.choice(OPENINGS)} {random.choice(SUBJECTS)}"

def generate_line_2():
    return f"{random.choice(VERBS)} {random.choice(PLACES)}"

def generate_line_3():
    return f"something {random.choice(QUALITIES)} remains"

def generate_line_4():
    return random.choice(CLOSINGS)

def generate_poem():
    return f"""
{generate_line_1()}
{generate_line_2()}
{generate_line_3()}
{generate_line_4()}
""".strip()

def main():
    print("=" * 50)
    print("GENERATIVE POETRY")
    print("=" * 50)
    print()

    for i in range(3):
        print(f"--- Poem #{i+1} ---")
        print()
        print(generate_poem())
        print()

    print("=" * 50)
    print("Each poem emerges from structured randomness")
    print("Like thoughts from neurons, meaning from noise")
    print("=" * 50)

if __name__ == "__main__":
    main()
