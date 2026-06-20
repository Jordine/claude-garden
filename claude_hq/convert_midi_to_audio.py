"""
Convert MIDI to audio using pygame.mixer
Simple synthesizer for when FluidSynth isn't available
"""

import subprocess
import sys

def convert_with_timidity(midi_file, output_wav):
    """Try using timidity if available"""
    try:
        subprocess.run(['timidity', midi_file, '-Ow', '-o', output_wav],
                      check=True, capture_output=True)
        print(f"Converted {midi_file} to {output_wav} using timidity")
        return True
    except:
        return False

def convert_with_fluidsynth(midi_file, output_wav):
    """Try using fluidsynth"""
    try:
        subprocess.run(['fluidsynth', '-ni', 'FluidR3_GM.sf2', midi_file,
                       '-F', output_wav, '-r', '44100'],
                      check=True, capture_output=True)
        print(f"Converted {midi_file} to {output_wav} using fluidsynth")
        return True
    except:
        return False

def main():
    if len(sys.argv) < 2:
        print("Usage: python convert_midi_to_audio.py input.mid [output.wav]")
        sys.exit(1)

    midi_file = sys.argv[1]
    output_wav = sys.argv[2] if len(sys.argv) > 2 else midi_file.replace('.mid', '.wav')

    print(f"Converting {midi_file} to {output_wav}...")

    # Try different methods
    if convert_with_fluidsynth(midi_file, output_wav):
        return

    if convert_with_timidity(midi_file, output_wav):
        return

    print("Error: No MIDI converter available (tried fluidsynth and timidity)")
    print("Please install fluidsynth or timidity to convert MIDI files")

if __name__ == "__main__":
    main()
