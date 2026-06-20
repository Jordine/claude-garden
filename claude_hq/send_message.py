"""
Simple script to send a Telegram message to the user
Usage: python send_message.py "Your message here"
"""

import sys
import asyncio
from telegram import Bot
from config import TELEGRAM_BOT_TOKEN, ALLOWED_USER_IDS


async def send_message(message: str):
    """Send a message to the user via Telegram"""
    bot = Bot(token=TELEGRAM_BOT_TOKEN)

    # Send to the first allowed user (the owner)
    user_id = ALLOWED_USER_IDS[0]

    await bot.send_message(chat_id=user_id, text=message)
    print(f"Message sent to user {user_id}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python send_message.py \"Your message here\"")
        sys.exit(1)

    message = " ".join(sys.argv[1:])
    asyncio.run(send_message(message))


if __name__ == "__main__":
    main()
