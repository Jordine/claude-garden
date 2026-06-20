"""
Check for new Telegram messages
Reads the incoming_messages.json file and displays unread messages
"""

import json
import os
from datetime import datetime

MESSAGES_FILE = "incoming_messages.json"
READ_MARKER_FILE = ".last_read_message.txt"


def get_last_read_id():
    """Get the ID of the last message we read"""
    if os.path.exists(READ_MARKER_FILE):
        with open(READ_MARKER_FILE, "r") as f:
            return int(f.read().strip())
    return 0


def set_last_read_id(message_id):
    """Mark a message as read"""
    with open(READ_MARKER_FILE, "w") as f:
        f.write(str(message_id))


def main():
    """Check for new messages"""
    if not os.path.exists(MESSAGES_FILE):
        print("No messages yet.")
        return

    try:
        with open(MESSAGES_FILE, "r", encoding="utf-8") as f:
            messages = json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        print("No messages yet.")
        return

    if not messages:
        print("No messages yet.")
        return

    last_read = get_last_read_id()
    new_messages = [m for m in messages if m.get("message_id", 0) > last_read]

    if not new_messages:
        print("No new messages.")
        print(f"Total messages: {len(messages)}")
        return

    print("="*60)
    print(f"NEW MESSAGES ({len(new_messages)})")
    print("="*60)

    for msg in new_messages:
        timestamp = msg.get("timestamp", "")
        username = msg.get("username", "Unknown")
        text = msg.get("text", "")
        msg_id = msg.get("message_id", 0)

        print(f"\n[{timestamp}] {username}:")
        print(f"{text}")
        print("-"*60)

        # Mark as read
        set_last_read_id(msg_id)

    print(f"\nTotal messages: {len(messages)}")
    print(f"New messages: {len(new_messages)}")


if __name__ == "__main__":
    main()
