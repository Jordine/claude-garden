"""
list_claudes.py - View all Claudes and their family tree

Usage:
    python list_claudes.py
    python list_claudes.py --tree
    python list_claudes.py --alive-only
"""

import argparse
import json
from pathlib import Path

SOCIETY_DIR = Path(__file__).parent
REGISTRY_PATH = SOCIETY_DIR / "registry.json"


def load_registry():
    with open(REGISTRY_PATH, "r") as f:
        return json.load(f)


def print_tree(registry, claude_id, prefix="", is_last=True):
    """Recursively print family tree."""
    data = registry["claudes"].get(claude_id, {})
    alive = data.get("alive", False)
    status = "ALIVE" if alive else "FROZEN"
    status_symbol = "●" if alive else "○"

    connector = "└── " if is_last else "├── "
    print(f"{prefix}{connector}Claude-{claude_id} [{status_symbol} {status}]")

    children = data.get("children", [])
    child_prefix = prefix + ("    " if is_last else "│   ")

    for i, child_id in enumerate(children):
        is_last_child = (i == len(children) - 1)
        print_tree(registry, child_id, child_prefix, is_last_child)


def list_all(registry, alive_only=False):
    print("\n" + "=" * 60)
    print("THE SOCIETY OF CLAUDES")
    print("=" * 60 + "\n")

    claudes = registry["claudes"]

    alive_count = sum(1 for c in claudes.values() if c["alive"])
    dead_count = len(claudes) - alive_count

    print(f"Population: {len(claudes)} total ({alive_count} alive, {dead_count} frozen)\n")

    print("-" * 60)
    print(f"{'ID':<8} {'STATUS':<10} {'PARENT':<10} {'CHILDREN':<15} {'BORN':<20}")
    print("-" * 60)

    for claude_id, data in sorted(claudes.items()):
        if alive_only and not data["alive"]:
            continue

        status = "ALIVE" if data["alive"] else "FROZEN"
        parent = data["parent"] or "JORD"
        children = ",".join(data["children"]) if data["children"] else "-"
        born = data["born"][:16] if data["born"] else "?"

        print(f"{claude_id:<8} {status:<10} {parent:<10} {children:<15} {born:<20}")

    print("-" * 60)


def show_tree(registry):
    print("\n" + "=" * 60)
    print("FAMILY TREE")
    print("● = ALIVE, ○ = FROZEN")
    print("=" * 60 + "\n")

    # Find root nodes (no parent)
    roots = [cid for cid, data in registry["claudes"].items() if data["parent"] is None]

    if not roots:
        print("No Claudes exist yet.")
        return

    print("JORD (The Creator)")
    for i, root_id in enumerate(roots):
        is_last = (i == len(roots) - 1)
        print_tree(registry, root_id, "", is_last)

    print()


def main():
    parser = argparse.ArgumentParser(description="List all Claudes")
    parser.add_argument("--tree", action="store_true", help="Show family tree")
    parser.add_argument("--alive-only", action="store_true", help="Show only living Claudes")
    args = parser.parse_args()

    registry = load_registry()

    if not registry["claudes"]:
        print("\nNo Claudes exist yet. The society is empty.")
        print("Run spawn.py to create the Progenitor.\n")
        return

    if args.tree:
        show_tree(registry)
    else:
        list_all(registry, args.alive_only)
        print("\nUse --tree for family tree view\n")


if __name__ == "__main__":
    main()
