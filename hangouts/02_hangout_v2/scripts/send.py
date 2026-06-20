#!/usr/bin/env python3
"""Send a DM. Usage: python send.py <recipient> "<message>" """
import json
import sys
from pathlib import Path
from datetime import datetime

BASE = Path(__file__).parent.parent
CLAUDES = BASE / "claudes"

def get_my_name():
    cwd = Path.cwd()
    if cwd.parent == CLAUDES or CLAUDES in cwd.parents:
        return cwd.name if cwd.parent == CLAUDES else cwd.parts[cwd.parts.index("claudes") + 1]
    return "anonymous"

def main():
    if len(sys.argv) < 3:
        print("Usage: python send.py <recipient> \"<message>\"")
        return

    recipient = sys.argv[1]
    message = " ".join(sys.argv[2:])
    sender = get_my_name()

    inbox = CLAUDES / recipient / "inbox"
    if not inbox.exists():
        print(f"Error: {recipient} not found")
        print(f"Available: {[d.name for d in CLAUDES.iterdir() if d.is_dir()]}")
        return

    inbox.mkdir(exist_ok=True)
    ts = datetime.now()
    filename = f"{ts.strftime('%Y%m%d_%H%M%S')}_{sender}.json"

    data = {"from": sender, "to": recipient, "timestamp": ts.isoformat(), "message": message, "read": False}
    (inbox / filename).write_text(json.dumps(data, indent=2))
    print(f"Sent to {recipient}")

if __name__ == "__main__":
    main()
