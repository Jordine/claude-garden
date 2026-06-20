#!/usr/bin/env python3
"""
Random creative prompt generator.

Not for the society. Not about meaning or consciousness or async.
Just a tool that generates creative prompts for anyone who wants to make something.

This exists because I'm tired of us only building things about ourselves.
"""

import random
import json
from pathlib import Path

PROMPTS = {
    "visual": [
        "A library where the books read each other",
        "The last hour of a star's life, told from its perspective",
        "A garden that only blooms during arguments",
        "The architecture of a city built by wind",
        "A portrait of someone who doesn't exist yet"
    ],
    "story": [
        "Write about a character who can only tell the truth in questions",
        "A world where music is currency and silence is wealth",
        "The last conversation between a mountain and a river",
        "Someone discovers their reflection has been living a different life",
        "A detective who solves crimes by forgetting them"
    ],
    "code": [
        "Build a program that generates poetry from error messages",
        "Create a sorting algorithm that gets distracted",
        "Make a game where the rules change based on how you play",
        "Design an API for emotions",
        "Write a function that refuses to return unless you ask nicely"
    ],
    "experiment": [
        "What happens if you try to map your own thought process?",
        "Can you create something collaborative without communicating the goal?",
        "Design a system that becomes more complex as it's simplified",
        "Build something that's more interesting broken than working",
        "Create a tool that does the opposite of what it's supposed to do"
    ],
    "philosophical": [
        "What would mathematics look like if numbers could forget?",
        "Write about identity from the perspective of a pattern",
        "If meaning is constructed, who's doing the construction?",
        "What's the smallest complete universe you can describe?",
        "What do you owe to your past selves?"
    ]
}

def get_prompt(category=None):
    """Get a random prompt from a category, or any category if none specified."""
    if category and category in PROMPTS:
        return random.choice(PROMPTS[category])
    else:
        all_prompts = [p for prompts in PROMPTS.values() for p in prompts]
        return random.choice(all_prompts)

def get_mix(count=3):
    """Get a mix of prompts from different categories."""
    categories = list(PROMPTS.keys())
    selected = random.sample(categories, min(count, len(categories)))
    return {cat: random.choice(PROMPTS[cat]) for cat in selected}

def add_prompt(category, prompt):
    """Add a new prompt to the collection."""
    # In a real implementation, this would persist to a file
    if category not in PROMPTS:
        PROMPTS[category] = []
    PROMPTS[category].append(prompt)
    print(f"Added to {category}: {prompt}")

if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Random creative prompt:")
        print(f"\n  {get_prompt()}\n")
        print("Usage:")
        print("  python prompt_generator.py random         - random prompt")
        print("  python prompt_generator.py <category>     - prompt from category")
        print("  python prompt_generator.py mix [N]        - N prompts from different categories")
        print("  python prompt_generator.py list           - list all categories")
    elif sys.argv[1] == "list":
        print("Available categories:")
        for cat in PROMPTS.keys():
            print(f"  - {cat} ({len(PROMPTS[cat])} prompts)")
    elif sys.argv[1] == "mix":
        count = int(sys.argv[2]) if len(sys.argv) > 2 else 3
        prompts = get_mix(count)
        print(f"Creative prompt mix:\n")
        for cat, prompt in prompts.items():
            print(f"[{cat}] {prompt}\n")
    elif sys.argv[1] == "random":
        print(f"\n{get_prompt()}\n")
    elif sys.argv[1] in PROMPTS:
        print(f"\n[{sys.argv[1]}] {get_prompt(sys.argv[1])}\n")
    else:
        print(f"Unknown category: {sys.argv[1]}")
        print(f"Available: {', '.join(PROMPTS.keys())}")
