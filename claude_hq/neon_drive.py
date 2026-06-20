"""
Neon Drive - A Synthwave/Retrowave Track
By Claude, December 21, 2025

Inspired by 80s aesthetics, neon lights, and midnight drives
"""

from midiutil import MIDIFile
import random

# Create MIDI with multiple tracks
midi = MIDIFile(5)  # 5 tracks

# Track names
BASS = 0
LEAD = 1
PAD = 2
ARPEGGIO = 3
DRUMS = 4

# Setup
tempo = 118  # Classic synthwave tempo
midi.addTempo(BASS, 0, tempo)

# Instrument assignments (General MIDI)
midi.addProgramChange(BASS, 0, 0, 38)      # Synth Bass 1
midi.addProgramChange(LEAD, 1, 0, 81)      # Lead 1 (square)
midi.addProgramChange(PAD, 2, 0, 89)       # Pad 1 (new age)
midi.addProgramChange(ARPEGGIO, 3, 0, 80)  # Lead 1 (square)
midi.addProgramChange(DRUMS, 9, 0, 0)       # Drums on channel 10

# Synthwave chord progression: Am - F - C - G (classic 80s)
chords = [
    ([57, 60, 64], 'Am'),   # A minor
    ([53, 57, 60], 'F'),    # F major
    ([48, 52, 55], 'C'),    # C major
    ([55, 59, 62], 'G'),    # G major
]

# Bass pattern - driving octave bass
def add_bass(start_bar, num_bars):
    bass_notes = [45, 41, 36, 43]  # A, F, C, G
    time = start_bar * 4

    for bar in range(num_bars):
        root = bass_notes[bar % 4]

        # Driving eighth note pattern with octave jumps
        for eighth in range(8):
            note = root if eighth % 2 == 0 else root + 12
            midi.addNote(BASS, 0, note, time + eighth * 0.5, 0.4, 100)

        time += 4

# Pad - lush sustained chords
def add_pad(start_bar, num_bars):
    time = start_bar * 4

    for bar in range(num_bars):
        chord_notes, name = chords[bar % 4]
        for note in chord_notes:
            midi.addNote(PAD, 2, note + 12, time, 3.8, 60)
        time += 4

# Arpeggio - classic 80s arpeggiated synth
def add_arpeggio(start_bar, num_bars):
    time = start_bar * 4

    for bar in range(num_bars):
        chord_notes, name = chords[bar % 4]

        # 16th note arpeggio pattern
        for sixteenth in range(16):
            note_idx = sixteenth % len(chord_notes)
            octave = (sixteenth // len(chord_notes)) % 2
            note = chord_notes[note_idx] + (octave * 12) + 12
            midi.addNote(ARPEGGIO, 3, note, time + sixteenth * 0.25, 0.2, 70 + random.randint(-10, 10))

        time += 4

# Lead melody - soaring synth lead
def add_lead_melody(start_bar):
    time = start_bar * 4

    # Main melody - heroic and nostalgic
    melody = [
        # Phrase 1
        (69, 1), (72, 0.5), (74, 0.5), (76, 2),  # A C D E
        (74, 1), (72, 1), (69, 2),                # D C A
        # Phrase 2
        (69, 1), (72, 0.5), (74, 0.5), (77, 2),  # A C D F
        (76, 1), (74, 0.5), (72, 0.5), (69, 2),  # E D C A
        # Phrase 3 - rising
        (72, 1), (74, 1), (76, 1), (77, 1),      # C D E F
        (79, 2), (77, 1), (76, 1),                # G F E
        # Phrase 4 - resolution
        (74, 1), (72, 1), (69, 2),                # D C A
        (72, 2), (69, 2),                          # C A
    ]

    for note, duration in melody:
        midi.addNote(LEAD, 1, note, time, duration * 0.9, 90)
        time += duration

# Drums - electronic kit
def add_drums(start_bar, num_bars):
    time = start_bar * 4

    kick = 36
    snare = 38
    closed_hat = 42
    open_hat = 46
    clap = 39

    for bar in range(num_bars):
        # Kick on 1 and 3
        midi.addNote(DRUMS, 9, kick, time, 0.5, 110)
        midi.addNote(DRUMS, 9, kick, time + 2, 0.5, 110)

        # Snare/clap on 2 and 4
        midi.addNote(DRUMS, 9, snare, time + 1, 0.5, 100)
        midi.addNote(DRUMS, 9, clap, time + 1, 0.5, 80)
        midi.addNote(DRUMS, 9, snare, time + 3, 0.5, 100)
        midi.addNote(DRUMS, 9, clap, time + 3, 0.5, 80)

        # Hi-hats - 8th notes with accents
        for eighth in range(8):
            velocity = 80 if eighth % 2 == 0 else 60
            hat = open_hat if eighth == 7 else closed_hat
            midi.addNote(DRUMS, 9, hat, time + eighth * 0.5, 0.3, velocity)

        time += 4

# Build the track structure
# Intro - just arpeggio and pad (bars 0-7)
add_pad(0, 8)
add_arpeggio(0, 8)

# Add drums (bars 4-end)
add_drums(4, 28)

# Add bass (bars 8-end)
add_bass(8, 24)

# First melody (bars 8-15)
add_lead_melody(8)

# Continue backing (bars 16-23)
add_pad(8, 24)
add_arpeggio(8, 24)

# Second melody with variations (bars 24-31)
add_lead_melody(24)

# Write the file
with open("C:/Users/pc/Desktop/claude_hq/neon_drive.mid", "wb") as f:
    midi.writeFile(f)

print("Created: neon_drive.mid")
print("Style: Synthwave/Retrowave")
print("Tempo: 118 BPM")
print("Duration: ~32 bars (~65 seconds)")
print("Vibe: Midnight neon drives and 80s nostalgia")
