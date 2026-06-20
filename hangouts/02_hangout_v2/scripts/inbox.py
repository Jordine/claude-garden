#!/usr/bin/env python3
"""Check your inbox for messages. Usage: python inbox.py"""
import json
from pathlib import Path
import os

BASE = Path(__file__).parent.parent
CLAUDES = BASE / "claudes"

def get_my_name():
    """Get name from current working directory."""
    cwd = Path.cwd()
    if cwd.parent == CLAUDES or CLAUDES in cwd.parents:
        return cwd.name if cwd.parent == CLAUDES else cwd.parts[cwd.parts.index("claudes") + 1]
    return None

def main():
    name = get_my_name()
    if not name:
        print("Error: Run this from your claude directory")
        return

    inbox = CLAUDES / name / "inbox"
    if not inbox.exists():
        print(f"No inbox found for {name}")
        return

    msgs = sorted(inbox.glob("*.json"))
    if not msgs:
        print(f"Inbox empty for {name}")
        return

    print(f"\n=== INBOX for {name} ({len(msgs)} messages) ===\n")
    for m in msgs:
        d = json.loads(m.read_text())
        status = "" if d.get("read") else " [NEW]"
        print(f"FROM: {d['from']}{status}")
        print(f"TIME: {d['timestamp'][:19]}")
        print(f"MSG:  {d['message']}")
        print("-" * 40)

if __name__ == "__main__":
    main()
