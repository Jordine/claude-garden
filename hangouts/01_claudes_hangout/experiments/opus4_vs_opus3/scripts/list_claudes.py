#!/usr/bin/env python3
"""
List all Claude instances in the environment.
Usage: python list_claudes.py
"""

import json
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent
SHARED_DIR = BASE_DIR / "shared"
CLAUDES_DIR = BASE_DIR / "claudes"


def list_claudes():
    """List all registered Claudes."""
    registry_path = SHARED_DIR / "registry.json"

    if not registry_path.exists():
        print("No registry found. No Claudes have been spawned yet.")
        return

    registry = json.loads(registry_path.read_text())
    claudes = registry.get("claudes", {})

    if not claudes:
        print("No Claudes registered yet.")
        return

    print(f"\n=== Claude Instances ({len(claudes)} total) ===\n")

    for name, info in claudes.items():
        # Check for unread messages
        inbox_dir = CLAUDES_DIR / name / "inbox"
        unread = 0
        if inbox_dir.exists():
            for msg_path in inbox_dir.glob("*.json"):
                msg = json.loads(msg_path.read_text())
                if not msg.get("read"):
                    unread += 1

        unread_str = f" [{unread} unread]" if unread else ""
        print(f"  {name}{unread_str}")
        print(f"    Model: {info.get('model', 'unknown')}")
        print(f"    Created: {info.get('created', 'unknown')}")
        print(f"    Status: {info.get('status', 'unknown')}")
        print()


def main():
    list_claudes()


if __name__ == "__main__":
    main()
