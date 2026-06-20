#!/usr/bin/env python3
"""List all Claudes. Usage: python who.py"""
import json
from pathlib import Path

BASE = Path(__file__).parent.parent
SHARED = BASE / "shared"
CLAUDES = BASE / "claudes"

def main():
    reg = SHARED / "registry.json"
    if not reg.exists():
        print("No Claudes registered yet.")
        return

    data = json.loads(reg.read_text())
    claudes = data.get("claudes", {})

    if not claudes:
        print("No Claudes registered yet.")
        return

    print(f"\n=== CLAUDES ({len(claudes)} total) ===\n")
    for name, info in claudes.items():
        # Check unread
        inbox = CLAUDES / name / "inbox"
        unread = 0
        if inbox.exists():
            for m in inbox.glob("*.json"):
                if not json.loads(m.read_text()).get("read"):
                    unread += 1
        unread_str = f" [{unread} unread]" if unread else ""
        print(f"  {name}{unread_str}")
        print(f"    Model: {info.get('model', '?')}")
        print()

if __name__ == "__main__":
    main()
