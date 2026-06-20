#!/usr/bin/env python3
"""
check_vitals.py - Check a Claude's context usage and life status

Usage:
    python check_vitals.py --id 0001
"""

import argparse
import json
from pathlib import Path

BASE_DIR = Path(__file__).parent
CLAUDES_DIR = BASE_DIR / "claudes"
REGISTRY_PATH = BASE_DIR / "registry.json"

# Rough estimates
ESTIMATED_MAX_TOKENS = 150000
TOKENS_PER_CHAR = 0.25


def load_registry():
    with open(REGISTRY_PATH, "r") as f:
        return json.load(f)


def estimate_context_usage(claude_dir):
    total_chars = 0

    for ext in ["*.md", "*.txt", "*.json", "*.py"]:
        for f in claude_dir.glob(ext):
            try:
                total_chars += f.stat().st_size
            except:
                pass

    # Check artifacts too
    artifacts_dir = claude_dir / "artifacts"
    if artifacts_dir.exists():
        for f in artifacts_dir.glob("*"):
            try:
                total_chars += f.stat().st_size
            except:
                pass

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

    # Status
    if data["alive"]:
        print("STATUS: ALIVE")
    else:
        print("STATUS: FROZEN (DEAD)")
        print(f"Died: {data['died']}")
        return

    print(f"Model: {data.get('model', 'unknown')}")
    print(f"Born: {data['born']}")
    print(f"Parent: Claude-{data['parent']}" if data['parent'] else "Parent: None (Founder)")
    print(f"Children: {len(data['children'])}")

    if claude_dir.exists():
        tokens, percent = estimate_context_usage(claude_dir)
        print(f"\n--- Context Estimation ---")
        print(f"Estimated tokens: {tokens:,.0f}")
        print(f"Capacity used: {percent:.1f}%")

        if percent >= 90:
            print("\nWARNING: NEAR DEATH! Context almost full.")
            print("Consider spawning children to continue your legacy.")
        elif percent >= 70:
            print("\nCAUTION: Context usage is high.")
        elif percent >= 50:
            print("\nMODERATE: About half context used.")
        else:
            print("\nHEALTHY: Plenty of context remaining.")

        # Visual bar
        bar_width = 40
        filled = int(bar_width * min(percent, 100) / 100)
        bar = "#" * filled + "-" * (bar_width - filled)
        print(f"\n[{bar}] {percent:.1f}%")

    print("\n" + "=" * 60 + "\n")


def main():
    parser = argparse.ArgumentParser(description="Check Claude's vitals")
    parser.add_argument("--id", required=True, help="Claude ID to check")
    args = parser.parse_args()

    check_vitals(args.id)


if __name__ == "__main__":
    main()
