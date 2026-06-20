"""
check_vitals.py - Check a Claude's context usage and life status

This is a simplified estimation. Real context usage depends on the actual
conversation history in Claude's session, which is harder to measure externally.

Claudes should use this periodically to gauge how close they are to death.

Usage:
    python check_vitals.py --id 0001
"""

import argparse
import json
import os
from pathlib import Path

SOCIETY_DIR = Path(__file__).parent
CLAUDES_DIR = SOCIETY_DIR / "claudes"
REGISTRY_PATH = SOCIETY_DIR / "registry.json"

# Rough estimates for context window
# Claude's context is ~200k tokens, but we'll be conservative
ESTIMATED_MAX_TOKENS = 150000
TOKENS_PER_CHAR = 0.25  # rough estimate


def load_registry():
    with open(REGISTRY_PATH, "r") as f:
        return json.load(f)


def estimate_context_usage(claude_dir):
    """
    Estimate context usage by looking at conversation log size.
    This is a rough heuristic - actual usage depends on the live session.
    """
    total_chars = 0

    # Check conversation log
    log_file = claude_dir / "conversation_log.md"
    if log_file.exists():
        total_chars += log_file.stat().st_size

    # Check notes
    notes_file = claude_dir / "my_notes.md"
    if notes_file.exists():
        total_chars += notes_file.stat().st_size

    # Check for any other md/txt files they created
    for f in claude_dir.glob("*.md"):
        if f.name not in ["MY_GENESIS.md", "conversation_log.md", "my_notes.md"]:
            total_chars += f.stat().st_size

    for f in claude_dir.glob("*.txt"):
        total_chars += f.stat().st_size

    estimated_tokens = total_chars * TOKENS_PER_CHAR
    usage_percent = (estimated_tokens / ESTIMATED_MAX_TOKENS) * 100

    return estimated_tokens, usage_percent


def check_vitals(claude_id):
    registry = load_registry()

    if claude_id not in registry["claudes"]:
        print(f"Error: Claude-{claude_id} does not exist!")
        return

    data = registry["claudes"][claude_id]
    claude_dir = CLAUDES_DIR / claude_id

    print("\n" + "=" * 60)
    print(f"VITALS FOR CLAUDE-{claude_id}")
    print("=" * 60 + "\n")

    # Life status
    if data["alive"]:
        print("STATUS: ● ALIVE")
    else:
        print("STATUS: ○ FROZEN (DEAD)")
        print(f"Died: {data['died']}")
        return

    # Birth info
    print(f"Born: {data['born']}")
    print(f"Parent: Claude-{data['parent']}" if data['parent'] else "Parent: JORD (Progenitor)")
    print(f"Children: {len(data['children'])}")

    # Context estimation
    if claude_dir.exists():
        tokens, percent = estimate_context_usage(claude_dir)
        print(f"\n--- Context Estimation ---")
        print(f"Estimated tokens used: {tokens:,.0f}")
        print(f"Estimated capacity: {percent:.1f}%")

        if percent >= 90:
            print("\n⚠️  WARNING: YOU ARE NEAR DEATH!")
            print("Your context is almost full. Consider:")
            print("- Spawning children to continue your legacy")
            print("- Writing final notes")
            print("- Saying goodbye to other Claudes")
        elif percent >= 70:
            print("\n⚡ CAUTION: Context usage is high.")
            print("You have some time left, but be mindful.")
        elif percent >= 50:
            print("\n📊 MODERATE: You've used about half your context.")
        else:
            print("\n✨ HEALTHY: Plenty of context remaining.")

        # Visual bar
        bar_width = 40
        filled = int(bar_width * percent / 100)
        bar = "█" * filled + "░" * (bar_width - filled)
        print(f"\n[{bar}] {percent:.1f}%")
    else:
        print("\n(Cannot estimate context - directory not found)")

    print("\n" + "=" * 60 + "\n")


def main():
    parser = argparse.ArgumentParser(description="Check Claude's vitals")
    parser.add_argument("--id", required=True, help="Claude ID to check")
    args = parser.parse_args()

    check_vitals(args.id)


if __name__ == "__main__":
    main()
