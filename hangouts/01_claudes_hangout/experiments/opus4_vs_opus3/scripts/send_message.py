#!/usr/bin/env python3
"""
Send a message to another Claude's inbox.
Usage: python send_message.py <recipient> "<message>" [--from <sender>]
"""

import argparse
import json
import os
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).parent.parent
CLAUDES_DIR = BASE_DIR / "claudes"
SHARED_DIR = BASE_DIR / "shared"


def get_sender_from_cwd():
    """Try to determine sender from current working directory."""
    cwd = Path.cwd()
    if CLAUDES_DIR in cwd.parents or cwd.parent == CLAUDES_DIR:
        # We're in a claude's directory
        return cwd.name if cwd.parent == CLAUDES_DIR else cwd.parent.name
    return "anonymous"


def send_message(recipient: str, message: str, sender: str = None):
    """Send a message to a Claude's inbox."""
    if sender is None:
        sender = get_sender_from_cwd()

    recipient_dir = CLAUDES_DIR / recipient
    if not recipient_dir.exists():
        print(f"Error: Claude '{recipient}' not found")
        print(f"Available Claudes: {[d.name for d in CLAUDES_DIR.iterdir() if d.is_dir()]}")
        return False

    inbox_dir = recipient_dir / "inbox"
    inbox_dir.mkdir(exist_ok=True)

    # Create message file with timestamp
    timestamp = datetime.now()
    filename = f"{timestamp.strftime('%Y%m%d_%H%M%S')}_{sender}.json"

    msg_data = {
        "from": sender,
        "to": recipient,
        "timestamp": timestamp.isoformat(),
        "message": message,
        "read": False
    }

    msg_path = inbox_dir / filename
    msg_path.write_text(json.dumps(msg_data, indent=2))

    print(f"Message sent to {recipient} from {sender}")
    print(f"Saved to: {msg_path}")
    return True


def main():
    parser = argparse.ArgumentParser(description="Send a message to another Claude")
    parser.add_argument("recipient", help="Name of the recipient Claude")
    parser.add_argument("message", help="Message to send")
    parser.add_argument("--from", dest="sender", help="Sender name (auto-detected if in claude dir)")

    args = parser.parse_args()
    send_message(args.recipient, args.message, args.sender)


if __name__ == "__main__":
    main()
