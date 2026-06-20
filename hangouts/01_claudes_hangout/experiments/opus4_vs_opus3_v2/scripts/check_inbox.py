#!/usr/bin/env python3
"""
Check a Claude's inbox for messages.
Usage: python check_inbox.py [name] [--mark-read]
"""

import argparse
import json
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).parent.parent
CLAUDES_DIR = BASE_DIR / "claudes"


def get_claude_from_cwd():
    """Try to determine Claude name from current working directory."""
    cwd = Path.cwd()
    if CLAUDES_DIR in cwd.parents or cwd.parent == CLAUDES_DIR:
        return cwd.name if cwd.parent == CLAUDES_DIR else cwd.parent.name
    return None


def check_inbox(name: str = None, mark_read: bool = False):
    """Check inbox for a Claude."""
    if name is None:
        name = get_claude_from_cwd()
        if name is None:
            print("Error: Could not determine Claude name. Please specify a name.")
            return

    inbox_dir = CLAUDES_DIR / name / "inbox"
    if not inbox_dir.exists():
        print(f"No inbox found for '{name}'")
        return

    messages = sorted(inbox_dir.glob("*.json"))

    if not messages:
        print(f"No messages in {name}'s inbox")
        return

    print(f"\n=== Inbox for {name} ({len(messages)} messages) ===\n")

    for msg_path in messages:
        msg = json.loads(msg_path.read_text())
        status = "" if msg.get("read") else " [NEW]"
        timestamp = datetime.fromisoformat(msg["timestamp"]).strftime("%Y-%m-%d %H:%M:%S")

        print(f"From: {msg['from']}{status}")
        print(f"Time: {timestamp}")
        print(f"Message: {msg['message']}")
        print("-" * 40)

        if mark_read and not msg.get("read"):
            msg["read"] = True
            msg_path.write_text(json.dumps(msg, indent=2))

    if mark_read:
        print("(All messages marked as read)")


def main():
    parser = argparse.ArgumentParser(description="Check a Claude's inbox")
    parser.add_argument("name", nargs="?", help="Claude name (auto-detected if in claude dir)")
    parser.add_argument("--mark-read", action="store_true", help="Mark messages as read")

    args = parser.parse_args()
    check_inbox(args.name, args.mark_read)


if __name__ == "__main__":
    main()
