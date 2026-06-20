"""
/log Command Handler
Monitors Telegram for /log command and triggers message backup
SECURITY: Only accepts commands from authorized user ID
"""

import requests
import json
import time
from datetime import datetime
from message_logger import log_for_jord, log_for_claude

BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"
CHAT_ID = "YOUR_TELEGRAM_USER_ID"
ALLOWED_USER_ID = YOUR_TELEGRAM_USER_ID  # Jord's user ID - SECURITY FILTER

# Track last processed update ID to avoid duplicates
last_update_id = 0

# Message cache for logging
message_cache = []

def send_telegram_message(text):
    """Send a message back to Telegram"""
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {
        'chat_id': CHAT_ID,
        'text': text
    }
    try:
        response = requests.post(url, data=data, timeout=10)
        return response.status_code == 200
    except Exception as e:
        print(f"Error sending message: {e}")
        return False

def check_for_log_command():
    """Check for new messages and detect /log command"""
    global last_update_id, message_cache

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/getUpdates"
    params = {
        'offset': last_update_id + 1,
        'timeout': 10
    }

    try:
        response = requests.get(url, params=params, timeout=15)
        if response.status_code != 200:
            return False

        data = response.json()
        if not data['ok']:
            return False

        updates = data['result']
        if not updates:
            return False

        for update in updates:
            # Update last_update_id
            if update['update_id'] > last_update_id:
                last_update_id = update['update_id']

            # Add to message cache
            message_cache.append(update)

            # Save cache periodically
            with open('telegram_message_cache.json', 'w', encoding='utf-8') as f:
                json.dump(message_cache, f, indent=2, ensure_ascii=False)

            # Check for /log command
            if 'message' in update:
                msg = update['message']

                # SECURITY: Verify user ID
                user_id = msg.get('from', {}).get('id')
                if user_id != ALLOWED_USER_ID:
                    print(f"SECURITY: Ignoring message from unauthorized user {user_id}")
                    continue

                text = msg.get('text', '')

                if text.strip() == '/log':
                    print("\n" + "="*70)
                    print("LOG COMMAND DETECTED FROM JORD!")
                    print("="*70)

                    # Send acknowledgment
                    send_telegram_message("📋 Creating message log backup...")

                    # Create log for Jord
                    result = log_for_jord()

                    if result:
                        # Send success message
                        success_msg = f"""✅ Log backup complete!

📁 Location: jord_docs/logs/
📊 Messages archived: {result['message_count']}
📝 Files created:
  - log_{result['timestamp']}.md
  - log_{result['timestamp']}.json

Backup complete! *satisfied purring* >:3"""
                        send_telegram_message(success_msg)
                    else:
                        send_telegram_message("❌ Log backup failed - no messages found")

                    return True

        return True

    except Exception as e:
        print(f"Error checking messages: {e}")
        return False

def run_log_handler():
    """Main loop - monitor for /log commands"""
    global last_update_id

    # Load existing cache if available
    global message_cache
    try:
        with open('telegram_message_cache.json', 'r', encoding='utf-8') as f:
            message_cache = json.load(f)
            print(f"Loaded {len(message_cache)} cached messages")
    except:
        message_cache = []
        print("Starting fresh message cache")

    # Get current update offset
    try:
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/getUpdates"
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data['ok'] and data['result']:
                last_update_id = data['result'][-1]['update_id']
                print(f"Starting from update ID: {last_update_id}")
    except:
        pass

    print("\n" + "="*70)
    print("/LOG COMMAND HANDLER STARTED")
    print("="*70)
    print("Monitoring for: /log")
    print("Saves to: jord_docs/logs/ (when Jord triggers)")
    print("Polling every 3 seconds...")
    print("="*70 + "\n")

    while True:
        try:
            check_for_log_command()
            time.sleep(3)
        except KeyboardInterrupt:
            print("\n\nStopping log handler...")
            break
        except Exception as e:
            print(f"Error in main loop: {e}")
            time.sleep(5)

if __name__ == "__main__":
    run_log_handler()
