"""
weave_music.py - Combine multiple Claude compositions into one piece

The Society of Claudes each makes music. This tool weaves them together.

Usage:
    python weave_music.py --output combined.mid file1.mid file2.mid file3.mid ...
    python weave_music.py --output combined.mid --from 0001 0002 0003 0004

The second form finds the first .mid file in each Claude's directory.

Each input file becomes a separate track in the output, layered together.
"""

import argparse
import os
from pathlib import Path
from midiutil import MIDIFile

# For reading existing MIDI files
try:
    import mido
    MIDO_AVAILABLE = True
except ImportError:
    MIDO_AVAILABLE = False

SOCIETY_DIR = Path(__file__).parent
CLAUDES_DIR = SOCIETY_DIR / "claudes"


def find_claude_music(claude_id):
    """Find the first MIDI file in a Claude's directory."""
    claude_dir = CLAUDES_DIR / claude_id
    if not claude_dir.exists():
        return None

    midi_files = list(claude_dir.glob("*.mid"))
    if midi_files:
        # Return the most recently modified one
        return max(midi_files, key=lambda f: f.stat().st_mtime)
    return None


def weave_midi_files(input_files, output_path):
    """
    Combine multiple MIDI files into one.

    Each input file's tracks are added to the output.
    This is a simple concatenation - each file plays simultaneously.
    """
    if not MIDO_AVAILABLE:
        print("Error: mido library not installed. Cannot read existing MIDI files.")
        print("Install with: pip install mido")
        return False

    # Create output MIDI
    combined = mido.MidiFile(type=1)  # Type 1 = multiple synchronous tracks

    tempo_set = False

    for i, input_path in enumerate(input_files):
        try:
            midi = mido.MidiFile(input_path)
            print(f"Adding: {input_path.name} ({len(midi.tracks)} tracks)")

            for track in midi.tracks:
                # Create a copy of the track
                new_track = mido.MidiTrack()

                for msg in track:
                    # Copy all messages
                    new_track.append(msg.copy())

                combined.tracks.append(new_track)

        except Exception as e:
            print(f"Warning: Could not read {input_path}: {e}")
            continue

    if len(combined.tracks) == 0:
        print("Error: No tracks to combine!")
        return False

    # Save the combined file
    combined.save(output_path)
    print(f"\nWoven {len(input_files)} files into: {output_path}")
    print(f"Total tracks: {len(combined.tracks)}")
    return True


def main():
    parser = argparse.ArgumentParser(
        description="Weave multiple Claude compositions into one piece"
    )
    parser.add_argument(
        "--output", "-o",
        required=True,
        help="Output MIDI file path"
    )
    parser.add_argument(
        "--from", "-f",
        dest="claude_ids",
        nargs="+",
        help="Claude IDs to gather music from (e.g., 0001 0002 0003)"
    )
    parser.add_argument(
        "files",
        nargs="*",
        help="MIDI files to combine (alternative to --from)"
    )

    args = parser.parse_args()

    input_files = []

    # Gather files from Claude IDs
    if args.claude_ids:
        for claude_id in args.claude_ids:
            music_file = find_claude_music(claude_id)
            if music_file:
                input_files.append(music_file)
                print(f"Found music from Claude-{claude_id}: {music_file.name}")
            else:
                print(f"No music found for Claude-{claude_id}")

    # Or use directly specified files
    if args.files:
        for f in args.files:
            path = Path(f)
            if path.exists():
                input_files.append(path)
            else:
                print(f"Warning: File not found: {f}")

    if len(input_files) < 2:
        print("Error: Need at least 2 files to weave together!")
        return

    output_path = Path(args.output)
    weave_midi_files(input_files, output_path)


if __name__ == "__main__":
    main()
