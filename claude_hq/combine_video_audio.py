"""
Combine video and audio into a single MP4
"""
from moviepy.video.io.VideoFileClip import VideoFileClip
from moviepy.audio.io.AudioFileClip import AudioFileClip
import os
from datetime import datetime

def combine_video_audio(video_file, audio_file, output_file=None):
    """Combine video and audio files into one MP4"""
    print(f"[*] Loading video: {video_file}")
    video = VideoFileClip(video_file)
    video_duration = video.duration

    print(f"[*] Loading audio: {audio_file}")
    audio = AudioFileClip(audio_file)
    audio_duration = audio.duration

    print(f"[*] Video duration: {video_duration:.2f}s")
    print(f"[*] Audio duration: {audio_duration:.2f}s")

    # Trim audio to match video duration if needed
    if audio_duration > video_duration:
        print(f"[*] Trimming audio to match video duration")
        audio = audio.subclipped(0, video_duration)

    # Set the audio to the video
    print(f"[*] Combining video and audio...")
    final_video = video.with_audio(audio)

    # Generate output filename if not provided
    if output_file is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = f"neon_twilight_complete_{timestamp}.mp4"

    print(f"[*] Writing output: {output_file}")
    final_video.write_videofile(
        output_file,
        codec='libx264',
        audio_codec='aac',
        fps=30,
        preset='medium'
    )

    # Clean up
    video.close()
    audio.close()
    final_video.close()

    # Get file size
    file_size = os.path.getsize(output_file)
    size_mb = file_size / (1024 * 1024)

    print(f"\n[*] SUCCESS! Created: {output_file}")
    print(f"[*] Size: {size_mb:.2f} MB")
    print(f"[*] Duration: {video_duration:.2f} seconds")
    print(f"[*] Resolution: 800x600")
    print(f"[*] FPS: 30")

    return output_file

if __name__ == "__main__":
    # Find the most recent animation file
    import glob
    animation_files = glob.glob("neon_city_animation_*.mp4")
    if animation_files:
        latest_animation = max(animation_files, key=os.path.getctime)
        print(f"[*] Using animation: {latest_animation}")
        combine_video_audio(latest_animation, "neon_twilight.wav")
    else:
        print("[!] No animation file found!")
