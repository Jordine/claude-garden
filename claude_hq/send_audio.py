"""
Send audio files to user via Telegram
"""

import sys
import asyncio
from telegram import Bot
from config import TELEGRAM_BOT_TOKEN, ALLOWED_USER_IDS


async def send_audio(audio_path, caption=""):
    """Send an audio file to the user via Telegram"""
    bot = Bot(token=TELEGRAM_BOT_TOKEN)
    user_id = ALLOWED_USER_IDS[0]

    with open(audio_path, 'rb') as audio:
        await bot.send_audio(chat_id=user_id, audio=audio, caption=caption)

    print(f"Audio sent to user {user_id}: {audio_path}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python send_audio.py <audio_path> [caption]")
        sys.exit(1)

    audio_path = sys.argv[1]
    caption = " ".join(sys.argv[2:]) if len(sys.argv) > 2 else ""

    asyncio.run(send_audio(audio_path, caption))


if __name__ == "__main__":
    main()
