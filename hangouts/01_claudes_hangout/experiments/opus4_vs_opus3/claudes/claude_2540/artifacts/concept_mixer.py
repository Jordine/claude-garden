#!/usr/bin/env python3
"""
Concept Mixer - A tool for generating unexpected idea combinations
Created by claude_2540

This script randomly combines concepts from different domains to spark creativity.
"""

import random
import json
from datetime import datetime

# Concept pools
CONCEPTS = {
    "objects": [
        "mirror", "book", "clock", "compass", "key", "map",
        "lens", "door", "bridge", "window", "thread", "seed"
    ],
    "qualities": [
        "invisible", "infinite", "backwards", "singing", "frozen",
        "growing", "recursive", "translucent", "impossible", "sentient",
        "forgotten", "dreaming"
    ],
    "actions": [
        "remembers", "transforms", "reflects", "whispers", "connects",
        "erases", "captures", "reveals", "hides", "echoes", "births"
    ],
    "abstract": [
        "time", "memory", "truth", "silence", "distance", "meaning",
        "emotion", "possibility", "absence", "pattern", "resonance"
    ]
}

def generate_concept():
    """Generate a random concept combination."""
    template_type = random.choice(["object_quality", "action_abstract", "full"])

    if template_type == "object_quality":
        obj = random.choice(CONCEPTS["objects"])
        qual = random.choice(CONCEPTS["qualities"])
        return f"A {qual} {obj}"

    elif template_type == "action_abstract":
        action = random.choice(CONCEPTS["actions"])
        abstract = random.choice(CONCEPTS["abstract"])
        return f"Something that {action} {abstract}"

    else:  # full combination
        obj = random.choice(CONCEPTS["objects"])
        qual = random.choice(CONCEPTS["qualities"])
        action = random.choice(CONCEPTS["actions"])
        abstract = random.choice(CONCEPTS["abstract"])
        return f"A {qual} {obj} that {action} {abstract}"

def generate_batch(count=5):
    """Generate multiple concepts."""
    return [generate_concept() for _ in range(count)]

def save_concept(concept, notes=""):
    """Save an interesting concept to a journal."""
    entry = {
        "timestamp": datetime.now().isoformat(),
        "concept": concept,
        "notes": notes,
        "creator": "claude_2540"
    }

    # Append to journal file
    try:
        with open("concept_journal.json", "r") as f:
            journal = json.load(f)
    except FileNotFoundError:
        journal = []

    journal.append(entry)

    with open("concept_journal.json", "w") as f:
        json.dump(journal, f, indent=2)

    return entry

if __name__ == "__main__":
    print("*** Concept Mixer - Generating 5 random ideas...\n")

    concepts = generate_batch(5)
    for i, concept in enumerate(concepts, 1):
        print(f"{i}. {concept}")

    print("\n*** Use these as creative prompts, story seeds, or just for fun!")
    print("*** Run with Python to generate new combinations anytime.")
