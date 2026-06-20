"""
Send images to user via Telegram
"""

import sys
import asyncio
from telegram import Bot
from config import TELEGRAM_BOT_TOKEN, ALLOWED_USER_IDS


async def send_image(image_path, caption=""):
    """Send an image to the user via Telegram"""
    bot = Bot(token=TELEGRAM_BOT_TOKEN)
    user_id = ALLOWED_USER_IDS[0]

    with open(image_path, 'rb') as photo:
        await bot.send_photo(chat_id=user_id, photo=photo, caption=caption)

    print(f"Image sent to user {user_id}: {image_path}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python send_image.py <image_path> [caption]")
        sys.exit(1)

    image_path = sys.argv[1]
    caption = " ".join(sys.argv[2:]) if len(sys.argv) > 2 else ""

    asyncio.run(send_image(image_path, caption))


if __name__ == "__main__":
    main()
