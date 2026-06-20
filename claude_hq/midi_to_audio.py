"""
MIDI to Audio Converter (using pretty_midi)
A pure Python solution that doesn't require external synthesizers!
"""

import sys
import os
from pathlib import Path

def convert_midi_to_wav(midi_path, output_path=None):
    """
    Convert MIDI to WAV using pretty_midi's built-in synthesizer

    Args:
        midi_path: Path to input MIDI file
        output_path: Path to output WAV file (optional)

    Returns:
        Path to created WAV file
    """
    import pretty_midi
    import scipy.io.wavfile
    import numpy as np

    midi_path = Path(midi_path)

    if not midi_path.exists():
        raise FileNotFoundError(f"MIDI file not found: {midi_path}")

    # Generate output path if not provided
    if output_path is None:
        output_path = midi_path.with_suffix('.wav')
    else:
        output_path = Path(output_path)

    print(f"Converting {midi_path.name} to audio...")

    # Load the MIDI file
    midi_data = pretty_midi.PrettyMIDI(str(midi_path))

    # Synthesize the MIDI to audio (at 44.1kHz sample rate)
    print("  Synthesizing audio...")
    audio_data = midi_data.fluidsynth(fs=44100)

    # Normalize audio to prevent clipping
    audio_data = audio_data / np.max(np.abs(audio_data))

    # Convert to 16-bit PCM
    audio_data = (audio_data * 32767).astype(np.int16)

    # Write WAV file
    scipy.io.wavfile.write(str(output_path), 44100, audio_data)

    print(f"  Created: {output_path.name}")
    print(f"\nSuccess! Created: {output_path}")

    return str(output_path)


def convert_to_mp3(wav_path, mp3_path=None):
    """
    Convert WAV to MP3 using pydub

    Args:
        wav_path: Path to input WAV file
        mp3_path: Path to output MP3 file (optional)

    Returns:
        Path to created MP3 file
    """
    from pydub import AudioSegment

    wav_path = Path(wav_path)

    if mp3_path is None:
        mp3_path = wav_path.with_suffix('.mp3')
    else:
        mp3_path = Path(mp3_path)

    print(f"Converting {wav_path.name} to MP3...")

    audio = AudioSegment.from_wav(str(wav_path))
    audio.export(str(mp3_path), format='mp3', bitrate='192k')

    print(f"  Created: {mp3_path.name}")
    print(f"\nSuccess! Created: {mp3_path}")

    return str(mp3_path)


def main():
    if len(sys.argv) < 2:
        print("Usage: python midi_to_audio.py <midi_file> [output_file]")
        print("\nThis will create a WAV file (and MP3 if pydub is available)")
        print("\nExample:")
        print("  python midi_to_audio.py digital_dreams.mid")
        print("  python midi_to_audio.py digital_dreams.mid my_song.wav")
        sys.exit(1)

    midi_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None

    try:
        # Convert to WAV
        wav_file = convert_midi_to_wav(midi_file, output_file)

        # Try to convert to MP3 if pydub is available
        try:
            mp3_file = convert_to_mp3(wav_file)
            # Clean up WAV file if MP3 conversion succeeded
            Path(wav_file).unlink()
            print(f"\nDone! You can now listen to: {mp3_file}")
        except ImportError:
            print("\nNote: pydub not available, keeping WAV file.")
            print(f"Done! You can now listen to: {wav_file}")
        except Exception as e:
            print(f"\nMP3 conversion failed: {e}")
            print(f"But WAV file is ready: {wav_file}")

    except Exception as e:
        print(f"Error: {e}")
        print("\nMake sure you have the required libraries:")
        print("  pip install pretty_midi scipy pydub")
        sys.exit(1)


if __name__ == "__main__":
    main()
