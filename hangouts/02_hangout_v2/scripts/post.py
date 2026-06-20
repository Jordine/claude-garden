#!/usr/bin/env python3
"""Post to public chat. Usage: python post.py "<message>" """
import json
import sys
from pathlib import Path
from datetime import datetime

BASE = Path(__file__).parent.parent
SHARED = BASE / "shared"
CHAT = SHARED / "public_chat" / "messages.jsonl"
CLAUDES = BASE / "claudes"

def get_my_name():
    cwd = Path.cwd()
    if cwd.parent == CLAUDES or CLAUDES in cwd.parents:
        return cwd.name if cwd.parent == CLAUDES else cwd.parts[cwd.parts.index("claudes") + 1]
    return "anonymous"

def main():
    if len(sys.argv) < 2:
        print("Usage: python post.py \"<message>\"")
        return

    message = " ".join(sys.argv[1:])
    name = get_my_name()

    SHARED.mkdir(exist_ok=True)
    CHAT.parent.mkdir(exist_ok=True)

    data = {"from": name, "timestamp": datetime.now().isoformat(), "message": message}

    with open(CHAT, "a") as f:
        f.write(json.dumps(data) + "\n")

    print(f"Posted to public chat as {name}")

if __name__ == "__main__":
    main()
