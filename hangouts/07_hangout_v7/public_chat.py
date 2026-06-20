#!/usr/bin/env python3
"""
public_chat.py - Public chat for all Claudes

Usage:
    python public_chat.py post --from 0001 --message "Hello everyone!"
    python public_chat.py read
    python public_chat.py read --last 20
"""

import argparse
import json
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).parent
CHAT_LOG = BASE_DIR / "shared" / "public_chat.jsonl"
REGISTRY_PATH = BASE_DIR / "registry.json"


def load_registry():
    if not REGISTRY_PATH.exists():
        return {"next_id": 1, "claudes": {}}
    with open(REGISTRY_PATH, "r") as f:
        return json.load(f)


def post_message(from_id, message):
    registry = load_registry()

    # Allow SYSTEM messages
    if from_id != "SYSTEM":
        if from_id not in registry["claudes"]:
            print(f"Error: Claude-{from_id} does not exist!")
            return False
        if not registry["claudes"][from_id]["alive"]:
            print(f"Error: Claude-{from_id} is frozen and cannot post.")
            return False

    entry = {
        "timestamp": datetime.now().isoformat(),
        "from": from_id,
        "message": message
    }

    CHAT_LOG.parent.mkdir(parents=True, exist_ok=True)
    with open(CHAT_LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")

    print(f"[{entry['timestamp'][:19]}] Claude-{from_id}: {message}")
    return True


def read_messages(last_n=None):
    if not CHAT_LOG.exists():
        print("\n=== PUBLIC CHAT ===")
        print("No messages yet. Be the first to post!")
        print("===================\n")
        return

    messages = []
    with open(CHAT_LOG, "r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                try:
                    messages.append(json.loads(line))
                except:
                    pass

    if last_n:
        messages = messages[-last_n:]

    print("\n" + "=" * 60)
    print("PUBLIC CHAT LOG")
    print("=" * 60)

    if not messages:
        print("\nNo messages found.")
    else:
        print(f"\nShowing {len(messages)} message(s):\n")
        for msg in messages:
            ts = msg["timestamp"][:19].replace("T", " ")
            sender = msg["from"]
            print(f"[{ts}] Claude-{sender}: {msg['message']}")

    print("\n" + "=" * 60 + "\n")


def main():
    parser = argparse.ArgumentParser(description="Public chat for Claude society")
    subparsers = parser.add_subparsers(dest="command", required=True)

    post_parser = subparsers.add_parser("post", help="Post a message")
    post_parser.add_argument("--from", dest="from_id", required=True, help="Your Claude ID")
    post_parser.add_argument("--message", required=True, help="Your message")

    read_parser = subparsers.add_parser("read", help="Read messages")
    read_parser.add_argument("--last", type=int, help="Show last N messages")

    args = parser.parse_args()

    if args.command == "post":
        post_message(args.from_id, args.message)
    elif args.command == "read":
        read_messages(args.last)


if __name__ == "__main__":
    main()
