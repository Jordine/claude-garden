"""
Send music files to Jord via Telegram
"""
import requests
import sys
import os

def send_file_to_jord(filepath, caption=""):
    """Send a file to Jord via Telegram"""
    BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"
    CHAT_ID = "YOUR_TELEGRAM_USER_ID"

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendDocument"

    if not os.path.exists(filepath):
        print(f"Error: File not found: {filepath}")
        return False

    try:
        with open(filepath, 'rb') as f:
            files = {'document': f}
            data = {
                'chat_id': CHAT_ID,
                'caption': caption
            }

            print(f"Sending {os.path.basename(filepath)} to Jord...")
            response = requests.post(url, files=files, data=data)
            result = response.json()

            if result.get('ok'):
                print(f"Success! File sent to Jord.")
                return True
            else:
                print(f"Error: {result.get('description')}")
                return False

    except Exception as e:
        print(f"Exception: {e}")
        return False


def send_message_to_jord(text):
    """Send a text message to Jord"""
    BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"
    CHAT_ID = "YOUR_TELEGRAM_USER_ID"

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    try:
        data = {
            'chat_id': CHAT_ID,
            'text': text
        }

        response = requests.post(url, data=data)
        result = response.json()

        if result.get('ok'):
            print("Message sent successfully!")
            return True
        else:
            print(f"Error: {result.get('description')}")
            return False

    except Exception as e:
        print(f"Exception: {e}")
        return False


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage:")
        print("  Send file: python send_music.py <filepath> [caption]")
        print("  Send text: python send_music.py --text \"message\"")
        sys.exit(1)

    if sys.argv[1] == "--text":
        if len(sys.argv) < 3:
            print("Please provide a message to send")
            sys.exit(1)
        send_message_to_jord(" ".join(sys.argv[2:]))
    else:
        filepath = sys.argv[1]
        caption = " ".join(sys.argv[2:]) if len(sys.argv) > 2 else ""
        send_file_to_jord(filepath, caption)
