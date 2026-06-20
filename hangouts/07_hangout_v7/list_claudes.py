#!/usr/bin/env python3
"""
list_claudes.py - List all Claudes in the society

Usage:
    python list_claudes.py
"""

import json
from pathlib import Path

BASE_DIR = Path(__file__).parent
REGISTRY_PATH = BASE_DIR / "registry.json"

MODEL_NAMES = {
    "opus": "Opus 4.5",
    "sonnet": "Sonnet 4.5",
    "haiku": "Haiku 4.5",
    "opus3": "Opus 3"
}


def list_claudes():
    if not REGISTRY_PATH.exists():
        print("No registry found. The society hasn't started yet.")
        return

    with open(REGISTRY_PATH, "r") as f:
        registry = json.load(f)

    claudes = registry.get("claudes", {})

    if not claudes:
        print("No Claudes exist yet. Run spawn.py to create one.")
        return

    living = [(cid, data) for cid, data in claudes.items() if data["alive"]]
    dead = [(cid, data) for cid, data in claudes.items() if not data["alive"]]

    print("\n" + "=" * 60)
    print("SOCIETY OF CLAUDES")
    print("=" * 60)

    print(f"\nLiving: {len(living)}  |  Frozen: {len(dead)}  |  Total: {len(claudes)}")

    if living:
        print("\n--- LIVING ---")
        for cid, data in sorted(living):
            model = MODEL_NAMES.get(data.get("model", ""), data.get("model", "?"))
            children = len(data.get("children", []))
            parent = data.get("parent", "None")
            print(f"  Claude-{cid} [{model}] - Parent: {parent}, Children: {children}")

    if dead:
        print("\n--- FROZEN ---")
        for cid, data in sorted(dead):
            model = MODEL_NAMES.get(data.get("model", ""), data.get("model", "?"))
            died = data.get("died", "?")[:10]
            print(f"  Claude-{cid} [{model}] - Died: {died}")

    # Family tree
    print("\n--- FAMILY TREE ---")
    founders = [cid for cid, data in claudes.items() if not data.get("parent")]

    def print_tree(cid, indent=0):
        data = claudes[cid]
        status = "ALIVE" if data["alive"] else "FROZEN"
        model = MODEL_NAMES.get(data.get("model", ""), "?")
        prefix = "  " * indent + ("+-" if indent > 0 else "")
        print(f"{prefix}Claude-{cid} [{model}] ({status})")
        for child_id in data.get("children", []):
            print_tree(child_id, indent + 1)

    for founder_id in sorted(founders):
        print_tree(founder_id)

    print("\n" + "=" * 60 + "\n")


if __name__ == "__main__":
    list_claudes()
