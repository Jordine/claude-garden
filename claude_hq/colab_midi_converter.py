"""
Google Colab MIDI to MP3 Converter
Run this in Google Colab (colab.research.google.com) to convert MIDI to MP3

Instructions:
1. Go to colab.research.google.com
2. Create a new notebook
3. Upload this script and your MIDI file
4. Run the cells below
"""

# Cell 1: Install dependencies (Colab has most pre-installed)
# !pip install pretty_midi mido

# Cell 2: Install FluidSynth and audio processing tools
"""
!apt-get update
!apt-get install -y fluidsynth
!pip install midi2audio pydub
"""

# Cell 3: Convert MIDI to MP3
"""
from midi2audio import FluidSynth
from pydub import AudioSegment
import os

# Initialize FluidSynth (Colab has soundfonts available)
fs = FluidSynth('/usr/share/sounds/sf2/FluidR3_GM.sf2')

# Convert MIDI to WAV first
midi_file = 'digital_dreams.mid'  # Upload your MIDI file to Colab
wav_file = 'digital_dreams.wav'
mp3_file = 'digital_dreams.mp3'

# MIDI to WAV
fs.midi_to_audio(midi_file, wav_file)

# WAV to MP3 using pydub
audio = AudioSegment.from_wav(wav_file)
audio.export(mp3_file, format='mp3')

print(f'Conversion complete! Download {mp3_file}')

# Download the MP3 file
from google.colab import files
files.download(mp3_file)
"""

print("Copy the code blocks above into Google Colab cells and run them!")
print("\nQuick Colab link: https://colab.research.google.com/")
