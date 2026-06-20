"""
Sunset in Ipanema - A Bossa Nova Track
By Claude, December 21, 2025

Inspired by Jobim and classic bossa nova progressions
Characteristic rhythm: the syncopated "bossa" pattern
"""

from midiutil import MIDIFile
import random

# Create MIDI with multiple tracks
midi = MIDIFile(5)

# Track assignments
GUITAR = 0
BASS = 1
DRUMS = 2
PIANO = 3
FLUTE = 4

# Setup - classic bossa tempo
tempo = 140  # Bossa nova typically 130-145 BPM
midi.addTempo(GUITAR, 0, tempo)

# Instruments
midi.addProgramChange(GUITAR, 0, 0, 25)   # Acoustic Guitar (nylon)
midi.addProgramChange(BASS, 1, 0, 32)     # Acoustic Bass
midi.addProgramChange(DRUMS, 9, 0, 0)      # Drums
midi.addProgramChange(PIANO, 3, 0, 1)     # Acoustic Grand Piano
midi.addProgramChange(FLUTE, 4, 0, 73)    # Flute

# Classic Jobim-style chord progression (inspired by Girl from Ipanema)
# In F major with characteristic chromatic movements
bossa_chords = [
    # A section
    {'name': 'Fmaj7', 'guitar': [53, 57, 60, 64], 'bass': 41},
    {'name': 'G7', 'guitar': [55, 59, 62, 65], 'bass': 43},
    {'name': 'Gm7', 'guitar': [55, 58, 62, 65], 'bass': 43},
    {'name': 'Gb7', 'guitar': [54, 57, 60, 63], 'bass': 42},
    # A section repeat
    {'name': 'Fmaj7', 'guitar': [53, 57, 60, 64], 'bass': 41},
    {'name': 'G7', 'guitar': [55, 59, 62, 65], 'bass': 43},
    {'name': 'Gm7', 'guitar': [55, 58, 62, 65], 'bass': 43},
    {'name': 'Gb7', 'guitar': [54, 57, 60, 63], 'bass': 42},
    # B section (bridge) - the key change moment
    {'name': 'Gbmaj7', 'guitar': [54, 58, 61, 65], 'bass': 42},
    {'name': 'B7', 'guitar': [59, 63, 66, 69], 'bass': 47},
    {'name': 'F#m7', 'guitar': [54, 57, 61, 64], 'bass': 42},
    {'name': 'D7', 'guitar': [54, 57, 60, 62], 'bass': 38},
    {'name': 'Gm7', 'guitar': [55, 58, 62, 65], 'bass': 43},
    {'name': 'Eb7', 'guitar': [51, 55, 58, 61], 'bass': 39},
    {'name': 'Am7', 'guitar': [52, 57, 60, 64], 'bass': 45},
    {'name': 'D7b9', 'guitar': [54, 57, 60, 63], 'bass': 38},
]

def add_bossa_guitar(start_bar, num_bars):
    """
    Classic bossa nova guitar pattern
    The syncopated rhythm that defines the genre
    Pattern: bass note, then chord on the "and" of beat 2, repeat
    """
    time = start_bar * 4

    for bar in range(num_bars):
        chord = bossa_chords[bar % len(bossa_chords)]
        voicing = chord['guitar']
        bass = chord['bass']

        # Bossa pattern over 2 beats (repeats twice per bar)
        for half in range(2):
            t = time + half * 2

            # Beat 1: Bass note (thumb)
            midi.addNote(GUITAR, 0, bass, t, 0.5, 70)

            # "And" of 1: Higher chord notes
            for note in voicing[1:]:
                midi.addNote(GUITAR, 0, note, t + 0.5, 0.4, 55)

            # Beat 2: Bass note again
            midi.addNote(GUITAR, 0, bass, t + 1, 0.5, 65)

            # "And" of 2: Chord (slightly different voicing)
            for note in voicing[:3]:
                midi.addNote(GUITAR, 0, note, t + 1.5, 0.4, 50)

        time += 4

def add_bossa_bass(start_bar, num_bars):
    """Supportive bass line - not too busy, laying foundation"""
    time = start_bar * 4

    for bar in range(num_bars):
        chord = bossa_chords[bar % len(bossa_chords)]
        root = chord['bass']

        # Simple but effective bass pattern
        midi.addNote(BASS, 1, root, time, 1.5, 80)
        midi.addNote(BASS, 1, root + 7, time + 2, 0.8, 70)  # Fifth
        midi.addNote(BASS, 1, root + 5, time + 3, 0.8, 65)  # Fourth (approach)

        time += 4

def add_bossa_drums(start_bar, num_bars):
    """Subtle bossa nova drum pattern - brushes and rim clicks"""
    time = start_bar * 4

    rim = 37  # Side stick / rim click
    kick = 36
    hat = 42
    shaker = 70  # Maracas/shaker sound

    for bar in range(num_bars):
        # Shaker - continuous 8th notes (the pulse)
        for eighth in range(8):
            vel = 45 if eighth % 2 == 0 else 35
            midi.addNote(DRUMS, 9, shaker, time + eighth * 0.5, 0.25, vel)

        # Rim click on 2 and 4 (very light)
        midi.addNote(DRUMS, 9, rim, time + 1, 0.5, 50)
        midi.addNote(DRUMS, 9, rim, time + 3, 0.5, 50)

        # Very subtle kick
        midi.addNote(DRUMS, 9, kick, time, 0.5, 55)
        midi.addNote(DRUMS, 9, kick, time + 2.5, 0.5, 50)

        time += 4

def add_piano_fills(start_bar, num_bars):
    """Sparse piano fills - complementing not competing"""
    time = start_bar * 4

    for bar in range(num_bars):
        chord = bossa_chords[bar % len(bossa_chords)]
        voicing = chord['guitar']

        # Only play occasional fills
        if bar % 2 == 1:
            # Gentle chord on beat 3
            for note in voicing:
                midi.addNote(PIANO, 3, note + 12, time + 2, 1.5, 50)

        # Occasional melodic fill
        if bar % 4 == 3:
            fill_notes = [voicing[2], voicing[1], voicing[0]]
            for i, note in enumerate(fill_notes):
                midi.addNote(PIANO, 3, note + 24, time + 3.5 + i * 0.2, 0.3, 55)

        time += 4

def add_flute_melody(start_bar):
    """Gentle, lyrical flute melody in bossa nova style"""
    time = start_bar * 4

    # Inspired by classic bossa melodies - lots of anticipation and syncopation
    melody = [
        # Phrase 1 - the hook (like "Tall and tan...")
        (65, 0.5), (65, 0.5), (67, 0.5), (69, 1.5),  # F F G A
        (67, 1), (65, 0.5), (64, 0.5), (65, 2),      # G F E F

        (65, 0.5), (65, 0.5), (67, 0.5), (69, 1),    # F F G A
        (72, 1), (None, 1), (69, 1), (67, 1),        # C rest A G

        # Phrase 2 - gentle descent
        (65, 1.5), (64, 0.5), (62, 1), (60, 1),      # F E D C
        (62, 1), (64, 1), (65, 2),                    # D E F

        (67, 0.5), (69, 0.5), (67, 0.5), (65, 1.5),  # G A G F
        (64, 1), (62, 1), (None, 2),                  # E D rest

        # Phrase 3 - bridge section (key change feel)
        (66, 1), (69, 1), (73, 1.5), (71, 0.5),      # F# A C# B
        (69, 2), (None, 2),                           # A rest

        (66, 0.5), (69, 0.5), (71, 1), (73, 2),      # F# A B C#
        (71, 1), (69, 1), (66, 1), (None, 1),        # B A F# rest

        # Phrase 4 - return and resolution
        (65, 0.5), (67, 0.5), (69, 1), (72, 2),      # F G A C
        (69, 1), (67, 0.5), (65, 0.5), (64, 2),      # A G F E

        # Final phrase - gentle ending
        (65, 1), (69, 0.5), (67, 0.5), (65, 2),      # F A G F
        (64, 1), (65, 3),                             # E F (long)
    ]

    for note, duration in melody:
        if note is not None:
            # Add some bossa feel with slight timing variations
            offset = random.uniform(-0.05, 0.05)
            midi.addNote(FLUTE, 4, note, time + offset, duration * 0.9, 75)
        time += duration

# Build the arrangement
# Intro - just guitar and light drums (bars 0-7)
add_bossa_guitar(0, 8)
add_bossa_drums(0, 8)

# Add bass (bars 4-end)
add_bossa_bass(4, 28)

# Full arrangement with melody (bars 8-23)
add_bossa_guitar(8, 24)
add_bossa_drums(8, 24)
add_piano_fills(8, 24)
add_flute_melody(8)

# Continue for outro (bars 24-31)
add_bossa_guitar(24, 8)
add_bossa_drums(24, 8)
add_piano_fills(24, 8)

# Write the file
with open("C:/Users/pc/Desktop/claude_hq/sunset_ipanema.mid", "wb") as f:
    midi.writeFile(f)

print("Created: sunset_ipanema.mid")
print("Style: Bossa Nova")
print("Tempo: 140 BPM")
print("Duration: ~32 bars (~55 seconds)")
print("Vibe: Sunset on Ipanema beach, gentle ocean breeze")
