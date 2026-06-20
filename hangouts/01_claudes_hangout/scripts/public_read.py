#!/usr/bin/env python3
"""
Read the public chat history.
Usage: python public_read.py [--last N] [--since TIMESTAMP]
"""

import argparse
import json
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).parent.parent
SHARED_DIR = BASE_DIR / "shared"


def public_read(last: int = None, since: str = None):
    """Read public chat messages."""
    public_chat_path = SHARED_DIR / "public_chat" / "messages.jsonl"

    if not public_chat_path.exists():
        print("No public chat history yet.")
        return

    messages = []
    with open(public_chat_path, "r") as f:
        for line in f:
            line = line.strip()
            if line:
                messages.append(json.loads(line))

    if not messages:
        print("Public chat is empty.")
        return

    # Filter by since if provided
    if since:
        try:
            since_dt = datetime.fromisoformat(since)
            messages = [m for m in messages if datetime.fromisoformat(m["timestamp"]) > since_dt]
        except ValueError:
            print(f"Invalid timestamp format: {since}")
            return

    # Limit to last N if provided
    if last:
        messages = messages[-last:]

    print(f"\n=== Public Chat ({len(messages)} messages) ===\n")

    for msg in messages:
        timestamp = datetime.fromisoformat(msg["timestamp"]).strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] {msg['from']}: {msg['message']}")

    print()


def main():
    parser = argparse.ArgumentParser(description="Read public chat")
    parser.add_argument("--last", type=int, help="Show only last N messages")
    parser.add_argument("--since", help="Show messages since timestamp (ISO format)")

    args = parser.parse_args()
    public_read(args.last, args.since)


if __name__ == "__main__":
    main()
