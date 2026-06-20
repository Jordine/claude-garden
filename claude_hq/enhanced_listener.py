"""
Enhanced Telegram Listener with file download support!
"""

import sys
import json
import time
import requests
import os
from datetime import datetime
from config import TELEGRAM_BOT_TOKEN, ALLOWED_USER_IDS

# Force UTF-8 encoding
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.stderr.reconfigure(encoding='utf-8', errors='replace')

API_URL = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}"
MESSAGES_FILE = "incoming_messages.json"
LAST_UPDATE_ID_FILE = ".last_update_id.txt"
DOWNLOADS_DIR = "telegram_downloads"
POLL_INTERVAL = 2


def get_last_update_id():
    try:
        with open(LAST_UPDATE_ID_FILE, "r") as f:
            return int(f.read().strip())
    except:
        return 0


def set_last_update_id(update_id):
    with open(LAST_UPDATE_ID_FILE, "w") as f:
        f.write(str(update_id))


def load_messages():
    try:
        with open(MESSAGES_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []


def save_messages(messages):
    with open(MESSAGES_FILE, "w", encoding="utf-8") as f:
        json.dump(messages, f, indent=2, ensure_ascii=False)


def get_updates(offset=None):
    params = {"timeout": 30}
    if offset:
        params["offset"] = offset

    try:
        response = requests.get(f"{API_URL}/getUpdates", params=params, timeout=35)
        return response.json()
    except Exception as e:
        print(f"Error getting updates: {e}", flush=True)
        return {"ok": False, "result": []}


def download_file(file_id, filename):
    """Download a file from Telegram"""
    try:
        # Create downloads directory
        os.makedirs(DOWNLOADS_DIR, exist_ok=True)

        # Get file path
        response = requests.get(f"{API_URL}/getFile?file_id={file_id}")
        file_data = response.json()

        if not file_data.get("ok"):
            print(f"Error getting file info: {file_data}", flush=True)
            return None

        file_path = file_data["result"]["file_path"]

        # Download file
        file_url = f"https://api.telegram.org/file/bot{TELEGRAM_BOT_TOKEN}/{file_path}"
        file_response = requests.get(file_url)

        local_path = os.path.join(DOWNLOADS_DIR, filename)
        with open(local_path, 'wb') as f:
            f.write(file_response.content)

        print(f"Downloaded file: {local_path}", flush=True)
        return local_path

    except Exception as e:
        print(f"Error downloading file: {e}", flush=True)
        return None


def process_update(update):
    """Process a single update including files"""
    if "message" not in update:
        return

    message = update["message"]
    user = message["from"]
    user_id = user["id"]

    if ALLOWED_USER_IDS and user_id not in ALLOWED_USER_IDS:
        print(f"Ignoring message from unauthorized user {user_id}", flush=True)
        return

    username = user.get("first_name", "Unknown")
    message_id = message["message_id"]
    timestamp = datetime.now().isoformat()

    messages = load_messages()

    # Handle text messages
    if "text" in message:
        text = message["text"]

        new_message = {
            "user_id": user_id,
            "username": username,
            "text": text,
            "timestamp": timestamp,
            "message_id": message_id
        }

        messages.append(new_message)
        save_messages(messages)

        print("="*70, flush=True)
        print(f"NEW MESSAGE RECEIVED!", flush=True)
        print("="*70, flush=True)
        print(f"From: {username}", flush=True)
        print(f"Time: {timestamp}", flush=True)
        print(f"Text: {text}", flush=True)
        print("="*70, flush=True)
        print("", flush=True)

    # Handle document files
    if "document" in message:
        doc = message["document"]
        file_id = doc["file_id"]
        file_name = doc.get("file_name", f"file_{message_id}")

        print("="*70, flush=True)
        print(f"FILE RECEIVED!", flush=True)
        print("="*70, flush=True)
        print(f"From: {username}", flush=True)
        print(f"Filename: {file_name}", flush=True)
        print(f"Size: {doc.get('file_size', 'unknown')} bytes", flush=True)
        print("="*70, flush=True)

        local_path = download_file(file_id, file_name)

        if local_path:
            new_message = {
                "user_id": user_id,
                "username": username,
                "type": "document",
                "filename": file_name,
                "local_path": local_path,
                "timestamp": timestamp,
                "message_id": message_id
            }
            messages.append(new_message)
            save_messages(messages)
            print(f"File saved to: {local_path}", flush=True)

        print("="*70, flush=True)
        print("", flush=True)


def main():
    print("="*70, flush=True)
    print("ENHANCED TELEGRAM LISTENER STARTED", flush=True)
    print("="*70, flush=True)
    print(f"Monitoring for user ID: {ALLOWED_USER_IDS}", flush=True)
    print(f"Polling every {POLL_INTERVAL} seconds", flush=True)
    print("Features: Text messages + File downloads!", flush=True)
    print("="*70, flush=True)
    print("", flush=True)

    last_update_id = get_last_update_id()

    while True:
        try:
            data = get_updates(offset=last_update_id + 1 if last_update_id else None)

            if not data.get("ok"):
                print(f"Error from Telegram API: {data}", flush=True)
                time.sleep(POLL_INTERVAL)
                continue

            updates = data.get("result", [])

            if updates:
                print(f"Received {len(updates)} update(s)", flush=True)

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
