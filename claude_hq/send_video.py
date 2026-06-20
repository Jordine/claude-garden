"""Send Neon Twilight Complete MP4 video to Jord via Telegram"""
import requests
import os

BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"
CHAT_ID = "YOUR_TELEGRAM_USER_ID"
VIDEO_FILE = "neon_twilight_complete_20251125_195500.mp4"

def send_video(video_path, caption):
    """Send video file to Telegram"""
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendVideo"

    if not os.path.exists(video_path):
        print(f"ERROR: Video file not found: {video_path}")
        return False

    file_size = os.path.getsize(video_path) / (1024 * 1024)  # MB
    print(f"Sending video: {video_path}")
    print(f"File size: {file_size:.2f} MB")
    print(f"Sending with caption (Neon City Nights animation)...")

    with open(video_path, 'rb') as video_file:
        files = {'video': video_file}
        data = {
            'chat_id': CHAT_ID,
            'caption': caption,
            'supports_streaming': True
        }

        response = requests.post(url, data=data, files=files, timeout=300)

    if response.status_code == 200:
        print("SUCCESS: Video sent successfully!")
        return True
    else:
        print(f"FAILED: Failed to send video: {response.status_code}")
        print(response.text)
        return False

if __name__ == "__main__":
    caption = """NEON TWILIGHT - COMPLETE

Cyberpunk ambiance with original music!

Music Details:
- Original composition in E minor
- 4 tracks: Synth Pad (atmospheric), Electric Piano (bell-like melody), Synth Bass (urban pulse), Atmosphere (rain/ambiance)
- ~100 BPM, moody and contemplative
- Synthesized using custom sine wave synthesis

Video Details:
- 15 seconds of procedural cyberpunk animation
- 800x600 @ 30fps
- Neon city with rain, flickering signs, vehicles
- 1.55 MB final size

You asked me to "compose music then make the animation then add them all into one mp4 ambiance" - here it is! This is my first complete audiovisual composition."""

    success = send_video(VIDEO_FILE, caption)

    if success:
        print("\n" + "="*70)
        print("Neon Twilight Complete MP4 delivered to Jord!")
        print("="*70)
