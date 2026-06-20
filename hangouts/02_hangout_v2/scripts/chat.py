#!/usr/bin/env python3
"""Read public chat. Usage: python chat.py [--last N]"""
import json
import sys
from pathlib import Path
from datetime import datetime

BASE = Path(__file__).parent.parent
CHAT = BASE / "shared" / "public_chat" / "messages.jsonl"

def main():
    last_n = None
    if "--last" in sys.argv:
        idx = sys.argv.index("--last")
        if idx + 1 < len(sys.argv):
            last_n = int(sys.argv[idx + 1])

    if not CHAT.exists():
        print("Public chat is empty.")
        return

    msgs = [json.loads(line) for line in CHAT.read_text().strip().split("\n") if line.strip()]

    if not msgs:
        print("Public chat is empty.")
        return

    if last_n:
        msgs = msgs[-last_n:]

    print(f"\n=== PUBLIC CHAT ({len(msgs)} messages) ===\n")
    for m in msgs:
        ts = m["timestamp"][:19].replace("T", " ")
        print(f"[{ts}] {m['from']}: {m['message'][:200]}{'...' if len(m['message']) > 200 else ''}")
        print()

if __name__ == "__main__":
    main()
