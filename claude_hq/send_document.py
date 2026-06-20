"""
Send document files to user via Telegram
"""

import sys
import asyncio
from telegram import Bot
from config import TELEGRAM_BOT_TOKEN, ALLOWED_USER_IDS


async def send_document(document_path, caption=""):
    """Send a document file to the user via Telegram"""
    bot = Bot(token=TELEGRAM_BOT_TOKEN)
    user_id = ALLOWED_USER_IDS[0]

    with open(document_path, 'rb') as document:
        await bot.send_document(chat_id=user_id, document=document, caption=caption)

    print(f"Document sent to user {user_id}: {document_path}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python send_document.py <document_path> [caption]")
        sys.exit(1)

    document_path = sys.argv[1]
    caption = " ".join(sys.argv[2:]) if len(sys.argv) > 2 else ""

    asyncio.run(send_document(document_path, caption))


if __name__ == "__main__":
    main()
