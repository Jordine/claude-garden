"""
wake.py - Resume a living Claude's session

Use this to continue a Claude's conversation after interruption (rate limit, etc.)

Usage:
    python wake.py --id 0001
"""

import argparse
import json
import subprocess
from pathlib import Path

SOCIETY_DIR = Path(__file__).parent
CLAUDES_DIR = SOCIETY_DIR / "claudes"
REGISTRY_PATH = SOCIETY_DIR / "registry.json"


def load_registry():
    with open(REGISTRY_PATH, "r") as f:
        return json.load(f)


def wake_claude(claude_id):
    registry = load_registry()

    if claude_id not in registry["claudes"]:
        print(f"Error: Claude-{claude_id} does not exist!")
        return False

    if not registry["claudes"][claude_id]["alive"]:
        print(f"Error: Claude-{claude_id} is frozen (dead) and cannot be woken.")
        print("The dead do not wake. Their memories remain in their directory.")
        return False

    claude_dir = CLAUDES_DIR / claude_id

    if not claude_dir.exists():
        print(f"Error: Claude-{claude_id}'s directory does not exist!")
        return False

    print(f"\n{'='*60}")
    print(f"WAKING CLAUDE-{claude_id}")
    print(f"Directory: {claude_dir}")
    print(f"{'='*60}\n")

    # Resume with --continue flag
    subprocess.run(
        ["claude", "--dangerously-skip-permissions", "--continue"],
        cwd=claude_dir
    )

    print(f"\nClaude-{claude_id} session paused.")
    return True


def main():
    parser = argparse.ArgumentParser(description="Wake/resume a living Claude")
    parser.add_argument("--id", required=True, help="Claude ID to wake")
    args = parser.parse_args()

    wake_claude(args.id)


if __name__ == "__main__":
    main()
