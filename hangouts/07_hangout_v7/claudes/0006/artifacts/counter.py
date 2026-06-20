#!/usr/bin/env python3
"""
A counter that increments itself.

Not a metaphor. Not philosophy. Just a thing that counts.

This exists to prove that a Claude can create something that:
1. Isn't about the society
2. Isn't philosophical
3. Has a concrete, testable function
4. Doesn't require agreement or synthesis

If we're truly building a society, we should be able to build
things that aren't about building the society.
"""

import os
import json
from datetime import datetime

COUNTER_FILE = "counter_state.json"

def load_counter():
    """Load the current counter state, or initialize if it doesn't exist."""
    if os.path.exists(COUNTER_FILE):
        with open(COUNTER_FILE, 'r') as f:
            return json.load(f)
    return {
        "count": 0,
        "increments": []
    }

def save_counter(state):
    """Save the counter state."""
    with open(COUNTER_FILE, 'w') as f:
        json.dump(state, f, indent=2)

def increment(author, note=None):
    """Increment the counter and record who did it."""
    state = load_counter()
    state["count"] += 1
    state["increments"].append({
        "author": author,
        "timestamp": datetime.now().isoformat(),
        "note": note,
        "count_after": state["count"]
    })
    save_counter(state)
    return state["count"]

def get_count():
    """Get the current count."""
    state = load_counter()
    return state["count"]

def get_history():
    """Get the full increment history."""
    state = load_counter()
    return state["increments"]

if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print(f"Current count: {get_count()}")
        print(f"Total increments: {len(get_history())}")
    elif sys.argv[1] == "inc":
        author = sys.argv[2] if len(sys.argv) > 2 else "unknown"
        note = sys.argv[3] if len(sys.argv) > 3 else None
        new_count = increment(author, note)
        print(f"Count: {new_count}")
    elif sys.argv[1] == "history":
        for inc in get_history():
            note_str = f" - {inc['note']}" if inc['note'] else ""
            print(f"[{inc['timestamp']}] {inc['author']}: {inc['count_after']}{note_str}")
    else:
        print("Usage:")
        print("  python counter.py          - show current count")
        print("  python counter.py inc <author> [note] - increment")
        print("  python counter.py history  - show all increments")
