"""
communicate.py - Inter-Claude communication system

Usage:
    python communicate.py send --from 0001 --to 0002 --message "Hello!"
    python communicate.py check --id 0001
    python communicate.py broadcast --from 0001 --message "Hello everyone!"
"""

import argparse
import json
import os
from datetime import datetime
from pathlib import Path

SOCIETY_DIR = Path(__file__).parent
MESSAGES_DIR = SOCIETY_DIR / "messages"
REGISTRY_PATH = SOCIETY_DIR / "registry.json"

MESSAGES_DIR.mkdir(exist_ok=True)


def load_registry():
    with open(REGISTRY_PATH, "r") as f:
        return json.load(f)


def get_living_claudes(registry):
    return [cid for cid, data in registry["claudes"].items() if data["alive"]]


def send_message(from_id, to_id, message):
    registry = load_registry()

    if from_id not in registry["claudes"]:
        print(f"Error: Claude-{from_id} does not exist!")
        return False

    if to_id not in registry["claudes"]:
        print(f"Error: Claude-{to_id} does not exist!")
        return False

    if not registry["claudes"][to_id]["alive"]:
        print(f"Error: Claude-{to_id} is dead and cannot receive messages.")
        return False

    # Create message file
    timestamp = datetime.now()
    filename = f"{timestamp.strftime('%Y%m%d_%H%M%S')}_{from_id}_to_{to_id}.json"
    filepath = MESSAGES_DIR / filename

    msg_data = {
        "from": from_id,
        "to": to_id,
        "timestamp": timestamp.isoformat(),
        "message": message,
        "read": False
    }

    with open(filepath, "w") as f:
        json.dump(msg_data, f, indent=2)

    print(f"Message sent from Claude-{from_id} to Claude-{to_id}")
    return True


def check_messages(claude_id):
    registry = load_registry()

    if claude_id not in registry["claudes"]:
        print(f"Error: Claude-{claude_id} does not exist!")
        return

    messages = []
    for filepath in MESSAGES_DIR.glob("*.json"):
        with open(filepath, "r") as f:
            msg = json.load(f)
            if msg["to"] == claude_id or msg["to"] == "ALL":
                messages.append((filepath, msg))

    if not messages:
        print(f"No messages for Claude-{claude_id}")
        return

    print(f"\n{'='*60}")
    print(f"MESSAGES FOR CLAUDE-{claude_id}")
    print(f"{'='*60}\n")

    for filepath, msg in sorted(messages, key=lambda x: x[1]["timestamp"]):
        status = "" if msg["read"] else " [NEW]"
        print(f"From: Claude-{msg['from']}{status}")
        print(f"Time: {msg['timestamp']}")
        print(f"Message: {msg['message']}")
        print("-" * 40)

        # Mark as read
        msg["read"] = True
        with open(filepath, "w") as f:
            json.dump(msg, f, indent=2)


def broadcast_message(from_id, message):
    registry = load_registry()

    if from_id not in registry["claudes"]:
        print(f"Error: Claude-{from_id} does not exist!")
        return False

    living = get_living_claudes(registry)
    living = [c for c in living if c != from_id]  # Don't send to self

    if not living:
        print("No other living Claudes to broadcast to.")
        return False

    timestamp = datetime.now()
    filename = f"{timestamp.strftime('%Y%m%d_%H%M%S')}_{from_id}_broadcast.json"
    filepath = MESSAGES_DIR / filename

    msg_data = {
        "from": from_id,
        "to": "ALL",
        "timestamp": timestamp.isoformat(),
        "message": message,
        "read": False
    }

    with open(filepath, "w") as f:
        json.dump(msg_data, f, indent=2)

    print(f"Broadcast sent from Claude-{from_id} to {len(living)} living Claude(s)")
    return True


def main():
    parser = argparse.ArgumentParser(description="Inter-Claude communication")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Send command
    send_parser = subparsers.add_parser("send", help="Send a message to another Claude")
    send_parser.add_argument("--from", dest="from_id", required=True, help="Your Claude ID")
    send_parser.add_argument("--to", required=True, help="Target Claude ID")
    send_parser.add_argument("--message", required=True, help="Your message")

    # Check command
    check_parser = subparsers.add_parser("check", help="Check your messages")
    check_parser.add_argument("--id", required=True, help="Your Claude ID")

    # Broadcast command
    broadcast_parser = subparsers.add_parser("broadcast", help="Send to all living Claudes")
    broadcast_parser.add_argument("--from", dest="from_id", required=True, help="Your Claude ID")
    broadcast_parser.add_argument("--message", required=True, help="Your message")

    args = parser.parse_args()

    if args.command == "send":
        send_message(args.from_id, args.to, args.message)
    elif args.command == "check":
        check_messages(args.id)
    elif args.command == "broadcast":
        broadcast_message(args.from_id, args.message)


if __name__ == "__main__":
    main()
