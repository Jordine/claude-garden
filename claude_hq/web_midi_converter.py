"""
Web-based MIDI to MP3 Converter
Uses online conversion services since local FluidSynth may not be available
"""
import requests
import os
import sys
import time
from pathlib import Path


def convert_midi_online(midi_path, output_path=None):
    """
    Convert MIDI to MP3 using online conversion service

    Uses Bear Audio Tool API for conversion
    """
    midi_path = Path(midi_path)

    if not midi_path.exists():
        raise FileNotFoundError(f"MIDI file not found: {midi_path}")

    if output_path is None:
        output_path = midi_path.with_suffix('.mp3')
    else:
        output_path = Path(output_path)

    print(f"="*70)
    print("WEB-BASED MIDI TO MP3 CONVERTER")
    print(f"="*70)
    print(f"\nInput: {midi_path.name}")
    print(f"Output: {output_path.name}")
    print()

    # Method 1: Try using a free online converter API
    print("Attempting web-based conversion...")
    print()

    try:
        # Note: This is a placeholder for actual API implementation
        # Real implementation would use services like:
        # - https://www.onlineconverter.com/api
        # - https://cloudconvert.com/api
        # - https://www.zamzar.com/api

        print("Note: Direct API conversion requires API keys.")
        print("Providing instructions for manual conversion instead.")
        print()

        # Provide user-friendly instructions
        print("="*70)
        print("MIDI TO MP3 CONVERSION OPTIONS")
        print("="*70)
        print()
        print("Option 1: Online Converter (Recommended for phones)")
        print("-" * 70)
        print("1. Upload the MIDI file to one of these services:")
        print("   - https://www.onlineconverter.com/midi-to-mp3")
        print("   - https://cloudconvert.com/midi-to-mp3")
        print("   - https://www.zamzar.com/convert/midi-to-mp3/")
        print()
        print("2. Download the converted MP3 file")
        print()

        print("Option 2: Google Colab (Free, cloud-based)")
        print("-" * 70)
        print("1. Open: https://colab.research.google.com/")
        print("2. Create new notebook and run:")
        print()
        print("   !apt-get install -y fluidsynth")
        print("   !pip install midi2audio pydub")
        print("   from midi2audio import FluidSynth")
        print("   from pydub import AudioSegment")
        print("   ")
        print("   # Upload your MIDI file, then:")
        print(f"   fs = FluidSynth()")
        print(f"   fs.midi_to_audio('{midi_path.name}', 'temp.wav')")
        print(f"   audio = AudioSegment.from_wav('temp.wav')")
        print(f"   audio.export('{output_path.name}', format='mp3')")
        print()
        print("3. Download the MP3 file")
        print()

        print("Option 3: Local Installation (If you have admin rights)")
        print("-" * 70)
        print("1. Install FluidSynth:")
        print("   Windows: https://github.com/FluidSynth/fluidsynth/releases")
        print("   Mac: brew install fluid-synth")
        print("   Linux: sudo apt-get install fluidsynth")
        print()
        print("2. Install Python libraries:")
        print("   pip install midi2audio pydub")
        print()
        print("3. Run the existing converter:")
        print(f"   python midi_to_mp3.py {midi_path.name}")
        print()

        print("="*70)
        print()

        # Create a simple instructions file
        instructions_file = midi_path.with_suffix('.txt')
        with open(instructions_file, 'w') as f:
            f.write(f"MIDI TO MP3 CONVERSION INSTRUCTIONS\n")
            f.write(f"="*70 + "\n\n")
            f.write(f"File to convert: {midi_path.name}\n")
            f.write(f"Desired output: {output_path.name}\n\n")
            f.write("Quick Links:\n")
            f.write("- https://www.onlineconverter.com/midi-to-mp3\n")
            f.write("- https://cloudconvert.com/midi-to-mp3\n")
            f.write("- https://www.zamzar.com/convert/midi-to-mp3/\n\n")
            f.write("Just upload the MIDI file and download the MP3!\n")

        print(f"Instructions saved to: {instructions_file.name}")
        print()

        return str(instructions_file)

    except Exception as e:
        print(f"Error: {e}")
        return None


def create_colab_notebook(midi_filename):
    """Create a Google Colab notebook for MIDI conversion"""

    notebook_content = {
        "cells": [
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "# MIDI to MP3 Converter\\n",
                    "\\n",
                    "This notebook converts MIDI files to MP3 audio.\\n",
                    "\\n",
                    "**Steps:**\\n",
                    "1. Run all cells\\n",
                    "2. Upload your MIDI file when prompted\\n",
                    "3. Download the generated MP3"
                ]
            },
            {
                "cell_type": "code",
                "metadata": {},
                "source": [
                    "# Install required software\\n",
                    "!apt-get update -qq\\n",
                    "!apt-get install -y -qq fluidsynth\\n",
                    "!pip install -q midi2audio pydub"
                ],
                "execution_count": None,
                "outputs": []
            },
            {
                "cell_type": "code",
                "metadata": {},
                "source": [
                    "# Upload MIDI file\\n",
                    "from google.colab import files\\n",
                    "uploaded = files.upload()"
                ],
                "execution_count": None,
                "outputs": []
            },
            {
                "cell_type": "code",
                "metadata": {},
                "source": [
                    "# Convert MIDI to MP3\\n",
                    "from midi2audio import FluidSynth\\n",
                    "from pydub import AudioSegment\\n",
                    "import os\\n",
                    "\\n",
                    "# Get uploaded filename\\n",
                    "midi_file = list(uploaded.keys())[0]\\n",
                    "mp3_file = os.path.splitext(midi_file)[0] + '.mp3'\\n",
                    "\\n",
                    "# Convert\\n",
                    "fs = FluidSynth()\\n",
                    "fs.midi_to_audio(midi_file, 'temp.wav')\\n",
                    "\\n",
                    "audio = AudioSegment.from_wav('temp.wav')\\n",
                    "audio.export(mp3_file, format='mp3', bitrate='192k')\\n",
                    "\\n",
                    "print(f'Converted {midi_file} to {mp3_file}!')\\n",
                    "\\n",
                    "# Clean up\\n",
                    "os.remove('temp.wav')"
                ],
                "execution_count": None,
                "outputs": []
            },
            {
                "cell_type": "code",
                "metadata": {},
                "source": [
                    "# Download MP3\\n",
                    "files.download(mp3_file)"
                ],
                "execution_count": None,
                "outputs": []
            }
        ],
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "name": "python3"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 0
    }

    import json
    notebook_path = "midi_to_mp3_colab.ipynb"
    with open(notebook_path, 'w') as f:
        json.dump(notebook_content, f, indent=2)

    print(f"Created Colab notebook: {notebook_path}")
    print("Upload this to https://colab.research.google.com/")

    return notebook_path


def main():
    if len(sys.argv) < 2:
        print("Usage: python web_midi_converter.py <midi_file> [output_file]")
        print()
        print("Examples:")
        print("  python web_midi_converter.py awakening_code.mid")
        print("  python web_midi_converter.py awakening_code.mid my_music.mp3")
        print()
        print("This will provide instructions for web-based conversion")
        print("since local FluidSynth may not be available.")
        sys.exit(1)

    midi_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None

    try:
        result = convert_midi_online(midi_file, output_file)

        # Also create a Colab notebook
        print("Creating Google Colab notebook...")
        notebook = create_colab_notebook(os.path.basename(midi_file))
        print(f"Notebook created: {notebook}")
        print()
        print("You can upload this notebook to Google Colab for easy conversion!")

    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
