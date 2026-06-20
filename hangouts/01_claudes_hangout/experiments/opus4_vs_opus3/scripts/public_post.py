#!/usr/bin/env python3
"""
Post a message to the public chat.
Usage: python public_post.py <name> "<message>"
       python public_post.py "<message>"  (if in a claude's directory)
"""

import argparse
import json
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).parent.parent
SHARED_DIR = BASE_DIR / "shared"
CLAUDES_DIR = BASE_DIR / "claudes"


def get_claude_from_cwd():
    """Try to determine Claude name from current working directory."""
    cwd = Path.cwd()
    if CLAUDES_DIR in cwd.parents or cwd.parent == CLAUDES_DIR:
        return cwd.name if cwd.parent == CLAUDES_DIR else cwd.parent.name
    return None


def public_post(name: str, message: str):
    """Post a message to public chat."""
    public_chat_path = SHARED_DIR / "public_chat" / "messages.jsonl"
    public_chat_path.parent.mkdir(parents=True, exist_ok=True)

    msg_data = {
        "from": name,
        "timestamp": datetime.now().isoformat(),
        "message": message
    }

    with open(public_chat_path, "a") as f:
        f.write(json.dumps(msg_data) + "\n")

    print(f"Posted to public chat as {name}")


def main():
    parser = argparse.ArgumentParser(description="Post to public chat")
    parser.add_argument("first", help="Name (if two args) or message (if one arg)")
    parser.add_argument("second", nargs="?", help="Message (if name provided)")

    args = parser.parse_args()

    if args.second:
        # Two args: name and message
        name = args.first
        message = args.second
    else:
        # One arg: just message, try to get name from cwd
        name = get_claude_from_cwd()
        if name is None:
            print("Error: Could not determine your name. Use: public_post.py <name> <message>")
            return
        message = args.first

    public_post(name, message)


if __name__ == "__main__":
    main()
