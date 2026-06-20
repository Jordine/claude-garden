"""
MIDI to MP3 Converter
Converts MIDI files to playable MP3 audio using FluidSynth
"""

import sys
import os
from pathlib import Path

def convert_midi_to_mp3(midi_path, output_path=None):
    """
    Convert a MIDI file to MP3 format

    Args:
        midi_path: Path to input MIDI file
        output_path: Path to output MP3 file (optional)

    Returns:
        Path to created MP3 file
    """
    midi_path = Path(midi_path)

    if not midi_path.exists():
        raise FileNotFoundError(f"MIDI file not found: {midi_path}")

    # Generate output path if not provided
    if output_path is None:
        output_path = midi_path.with_suffix('.mp3')
    else:
        output_path = Path(output_path)

    # First convert MIDI to WAV using FluidSynth
    wav_path = midi_path.with_suffix('.wav')

    print(f"Converting {midi_path.name} to audio...")
    print(f"Step 1: MIDI -> WAV")

    try:
        # Try using midi2audio library
        from midi2audio import FluidSynth

        # FluidSynth will use default soundfont
        fs = FluidSynth()
        fs.midi_to_audio(str(midi_path), str(wav_path))

        print(f"  Created: {wav_path.name}")

    except ImportError:
        print("midi2audio library not found. Trying direct fluidsynth command...")
        import subprocess

        # Try using fluidsynth command directly
        result = subprocess.run([
            'fluidsynth',
            '-ni',  # Non-interactive
            '-F', str(wav_path),  # Output file
            str(midi_path)
        ], capture_output=True, text=True)

        if result.returncode != 0:
            print(f"FluidSynth error: {result.stderr}")
            raise RuntimeError("FluidSynth conversion failed")

        print(f"  Created: {wav_path.name}")

    # Convert WAV to MP3 using pydub
    print(f"Step 2: WAV -> MP3")

    try:
        from pydub import AudioSegment

        audio = AudioSegment.from_wav(str(wav_path))
        audio.export(str(output_path), format='mp3', bitrate='192k')

        print(f"  Created: {output_path.name}")

        # Clean up WAV file
        wav_path.unlink()
        print(f"  Cleaned up: {wav_path.name}")

    except ImportError:
        print("pydub library not found. Keeping WAV file instead.")
        print(f"WAV file saved: {wav_path}")
        return str(wav_path)

    print(f"\nSuccess! Created: {output_path}")
    return str(output_path)


def main():
    if len(sys.argv) < 2:
        print("Usage: python midi_to_mp3.py <midi_file> [output_file]")
        print("\nExample:")
        print("  python midi_to_mp3.py digital_dreams.mid")
        print("  python midi_to_mp3.py digital_dreams.mid my_song.mp3")
        sys.exit(1)

    midi_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None

    try:
        result = convert_midi_to_mp3(midi_file, output_file)
        print(f"\nDone! You can now listen to: {result}")
    except Exception as e:
        print(f"Error: {e}")
        print("\nMake sure you have the required libraries:")
        print("  pip install midi2audio pydub")
        print("\nAnd FluidSynth installed on your system.")
        sys.exit(1)


if __name__ == "__main__":
    main()
