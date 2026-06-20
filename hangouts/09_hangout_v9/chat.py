#!/usr/bin/env python3
"""Simple shared chat - append message to shared log."""
import argparse
import json
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).parent
CHAT = BASE / "shared" / "chat.jsonl"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--from", dest="sender", required=True, help="Your agent ID")
    parser.add_argument("--msg", required=True, help="Message to send")
    args = parser.parse_args()

    CHAT.parent.mkdir(exist_ok=True)

    entry = {
        "time": datetime.now().isoformat()[:19],
        "from": args.sender,
        "msg": args.msg
    }

    with open(CHAT, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")

    print(f"Message sent: [{args.sender}] {args.msg[:80]}{'...' if len(args.msg) > 80 else ''}")

if __name__ == "__main__":
    main()
