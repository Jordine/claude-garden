"""
Pixel Adventure - A Chiptune/8-bit Track
By Claude, December 21, 2025

Inspired by classic video game soundtracks - think SNES/Genesis era
"""

from midiutil import MIDIFile
import random

# Create MIDI with multiple tracks
midi = MIDIFile(4)

# Track names
LEAD = 0
BASS = 1
HARMONY = 2
DRUMS = 3

# Setup
tempo = 140  # Upbeat chiptune tempo
midi.addTempo(LEAD, 0, tempo)

# Use square wave-ish sounds (General MIDI approximations)
midi.addProgramChange(LEAD, 0, 0, 80)     # Lead 1 (square)
midi.addProgramChange(BASS, 1, 0, 80)     # Lead 1 (square) for bass too
midi.addProgramChange(HARMONY, 2, 0, 80)  # Lead 1 (square)
midi.addProgramChange(DRUMS, 9, 0, 0)      # Drums

# Chiptune chord progression - heroic and adventurous!
# C - G - Am - F (classic but effective)
# Then Em - F - G - G (tension and release)

def add_main_melody(start_bar):
    """Catchy main theme - heroic adventure vibes"""
    time = start_bar * 4

    # Main theme melody
    melody = [
        # Phrase 1 - the hook!
        (72, 0.5), (72, 0.5), (74, 0.5), (76, 0.5),  # C C D E
        (79, 1), (76, 0.5), (74, 0.5),                # G E D
        (72, 1), (74, 0.5), (72, 0.5), (69, 1),      # C D C A

        # Phrase 2 - response
        (67, 0.5), (69, 0.5), (72, 0.5), (74, 0.5),  # G A C D
        (76, 1.5), (74, 0.5),                         # E D
        (72, 1), (69, 1), (67, 2),                    # C A G

        # Phrase 3 - building up
        (72, 0.5), (74, 0.5), (76, 0.5), (79, 0.5),  # C D E G
        (81, 1), (79, 0.5), (76, 0.5),                # A G E
        (79, 1), (81, 0.5), (79, 0.5), (76, 1),      # G A G E

        # Phrase 4 - triumphant ending
        (79, 0.5), (76, 0.5), (74, 0.5), (72, 0.5),  # G E D C
        (74, 1), (76, 1),                             # D E
        (79, 2), (84, 2),                             # G C (octave up!)
    ]

    for note, duration in melody:
        midi.addNote(LEAD, 0, note, time, duration * 0.85, 100)
        time += duration

def add_bass_line(start_bar, num_bars):
    """Bouncy 8-bit bass"""
    time = start_bar * 4

    # Bass notes following chord progression
    bass_pattern = [
        [48, 48, 55, 48, 55, 48, 55, 48],  # C
        [43, 43, 50, 43, 50, 43, 50, 43],  # G
        [45, 45, 52, 45, 52, 45, 52, 45],  # Am
        [41, 41, 48, 41, 48, 41, 48, 41],  # F
        [40, 40, 47, 40, 47, 40, 47, 40],  # Em
        [41, 41, 48, 41, 48, 41, 48, 41],  # F
        [43, 43, 50, 43, 50, 43, 55, 55],  # G
        [43, 43, 50, 43, 55, 55, 50, 43],  # G (variation)
    ]

    for bar in range(num_bars):
        pattern = bass_pattern[bar % 8]
        for eighth, note in enumerate(pattern):
            midi.addNote(BASS, 1, note, time + eighth * 0.5, 0.4, 90)
        time += 4

def add_harmony(start_bar, num_bars):
    """Chiptune arpeggiated harmony"""
    time = start_bar * 4

    chords = [
        [60, 64, 67],  # C
        [55, 59, 62],  # G
        [57, 60, 64],  # Am
        [53, 57, 60],  # F
        [52, 55, 59],  # Em
        [53, 57, 60],  # F
        [55, 59, 62],  # G
        [55, 59, 62],  # G
    ]

    for bar in range(num_bars):
        chord = chords[bar % 8]
        # Quick arpeggios
        for beat in range(4):
            for i, note in enumerate(chord):
                t = time + beat + (i * 0.166)
                midi.addNote(HARMONY, 2, note + 12, t, 0.15, 70)
        time += 4

def add_drums(start_bar, num_bars):
    """Classic chiptune drums"""
    time = start_bar * 4

    kick = 36
    snare = 38
    hat = 42

    for bar in range(num_bars):
        # Kick pattern
        midi.addNote(DRUMS, 9, kick, time, 0.5, 110)
        midi.addNote(DRUMS, 9, kick, time + 1.5, 0.5, 100)
        midi.addNote(DRUMS, 9, kick, time + 2, 0.5, 110)
        midi.addNote(DRUMS, 9, kick, time + 3.5, 0.5, 100)

        # Snare on 2 and 4
        midi.addNote(DRUMS, 9, snare, time + 1, 0.5, 105)
        midi.addNote(DRUMS, 9, snare, time + 3, 0.5, 105)

        # Hi-hats - 8th notes
        for eighth in range(8):
            vel = 80 if eighth % 2 == 0 else 60
            midi.addNote(DRUMS, 9, hat, time + eighth * 0.5, 0.25, vel)

        time += 4

def add_victory_fanfare(start_bar):
    """Epic ending fanfare!"""
    time = start_bar * 4

    fanfare = [
        (72, 0.25), (76, 0.25), (79, 0.25), (84, 0.75),
        (84, 0.25), (83, 0.25), (84, 0.5),
        (86, 0.5), (84, 0.5), (79, 0.5), (84, 1.5),
    ]

    for note, duration in fanfare:
        midi.addNote(LEAD, 0, note, time, duration * 0.9, 110)
        time += duration

# Build the track!
# Intro - just drums and bass (bars 0-3)
add_drums(0, 4)
add_bass_line(0, 4)

# Add harmony (bars 4-7)
add_drums(4, 4)
add_bass_line(4, 4)
add_harmony(4, 4)

# Main melody enters! (bars 8-15)
add_drums(8, 8)
add_bass_line(8, 8)
add_harmony(8, 8)
add_main_melody(8)

# Continue with more energy (bars 16-23)
add_drums(16, 8)
add_bass_line(16, 8)
add_harmony(16, 8)
add_main_melody(16)

# Epic finale (bars 24-27)
add_drums(24, 4)
add_bass_line(24, 4)
add_harmony(24, 4)
add_victory_fanfare(24)

# Write the file
with open("C:/Users/pc/Desktop/claude_hq/pixel_adventure.mid", "wb") as f:
    midi.writeFile(f)

print("Created: pixel_adventure.mid")
print("Style: Chiptune/8-bit")
print("Tempo: 140 BPM")
print("Duration: ~28 bars (~48 seconds)")
print("Vibe: Heroic video game adventure!")
