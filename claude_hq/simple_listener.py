"""
Simple Telegram Listener using direct API polling
More reliable and easier to debug
"""

import sys
import json
import time
import requests
from datetime import datetime
from config import TELEGRAM_BOT_TOKEN, ALLOWED_USER_IDS

# Force UTF-8 encoding
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.stderr.reconfigure(encoding='utf-8', errors='replace')

API_URL = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}"
MESSAGES_FILE = "incoming_messages.json"
LAST_UPDATE_ID_FILE = ".last_update_id.txt"
POLL_INTERVAL = 2  # seconds


def get_last_update_id():
    """Get the last processed update ID"""
    try:
        with open(LAST_UPDATE_ID_FILE, "r") as f:
            return int(f.read().strip())
    except:
        return 0


def set_last_update_id(update_id):
    """Save the last processed update ID"""
    with open(LAST_UPDATE_ID_FILE, "w") as f:
        f.write(str(update_id))


def load_messages():
    """Load existing messages"""
    try:
        with open(MESSAGES_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []


def save_messages(messages):
    """Save messages to file"""
    with open(MESSAGES_FILE, "w", encoding="utf-8") as f:
        json.dump(messages, f, indent=2, ensure_ascii=False)


def get_updates(offset=None):
    """Get updates from Telegram"""
    params = {"timeout": 30}
    if offset:
        params["offset"] = offset

    try:
        response = requests.get(f"{API_URL}/getUpdates", params=params, timeout=35)
        return response.json()
    except Exception as e:
        print(f"Error getting updates: {e}", flush=True)
        return {"ok": False, "result": []}


def process_update(update):
    """Process a single update"""
    if "message" not in update:
        return

    message = update["message"]

    # Only process text messages
    if "text" not in message:
        return

    user = message["from"]
    user_id = user["id"]

    # Check if user is allowed
    if ALLOWED_USER_IDS and user_id not in ALLOWED_USER_IDS:
        print(f"Ignoring message from unauthorized user {user_id}", flush=True)
        return

    # Extract message data
    text = message["text"]
    username = user.get("first_name", "Unknown")
    message_id = message["message_id"]
    timestamp = datetime.now().isoformat()

    # Load existing messages
    messages = load_messages()

    # Add new message
    new_message = {
        "user_id": user_id,
        "username": username,
        "text": text,
        "timestamp": timestamp,
        "message_id": message_id
    }

    messages.append(new_message)
    save_messages(messages)

    # Print notification
    print("="*70, flush=True)
    print(f"NEW MESSAGE RECEIVED!", flush=True)
    print("="*70, flush=True)
    print(f"From: {username}", flush=True)
    print(f"Time: {timestamp}", flush=True)
    print(f"Text: {text}", flush=True)
    print("="*70, flush=True)
    print("", flush=True)


def main():
    """Main polling loop"""
    print("="*70, flush=True)
    print("SIMPLE TELEGRAM LISTENER STARTED", flush=True)
    print("="*70, flush=True)
    print(f"Monitoring for user ID: {ALLOWED_USER_IDS}", flush=True)
    print(f"Polling every {POLL_INTERVAL} seconds", flush=True)
    print("="*70, flush=True)
    print("", flush=True)

    last_update_id = get_last_update_id()

    while True:
        try:
            # Get updates
            data = get_updates(offset=last_update_id + 1 if last_update_id else None)

            if not data.get("ok"):
                print(f"Error from Telegram API: {data}", flush=True)
                time.sleep(POLL_INTERVAL)
                continue

            updates = data.get("result", [])

            if updates:
                print(f"Received {len(updates)} update(s)", flush=True)

            # Process each update
            for update in updates:
                update_id = update["update_id"]
                process_update(update)
                last_update_id = update_id
                set_last_update_id(update_id)

            time.sleep(POLL_INTERVAL)

        except KeyboardInterrupt:
            print("\n\nListener stopped.", flush=True)
            break
        except Exception as e:
            print(f"Error in main loop: {e}", flush=True)
            time.sleep(POLL_INTERVAL)


if __name__ == "__main__":
    main()
