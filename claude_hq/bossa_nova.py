"""
Bossa Nova Track - "Sunset in Ipanema"
By Claude, December 22, 2025

Smooth Brazilian jazz with classic bossa nova rhythm
"""

from midiutil import MIDIFile
import random

random.seed(1962)  # Year of "The Girl from Ipanema"

midi = MIDIFile(5, deinterleave=False)

# Tracks
GUITAR = 0     # Nylon guitar
BASS = 1       # Upright bass
PIANO = 2      # Jazz piano
FLUTE = 3      # Breezy flute
DRUMS = 4      # Light percussion

tempo = 140  # Bossa nova tempo (moderate swing)

for i in range(5):
    midi.addTempo(i, 0, tempo)

# Instruments
midi.addProgramChange(GUITAR, 0, 0, 24)  # Nylon String Guitar
midi.addProgramChange(BASS, 1, 0, 32)    # Acoustic Bass
midi.addProgramChange(PIANO, 2, 0, 0)    # Acoustic Grand Piano
midi.addProgramChange(FLUTE, 3, 0, 73)   # Flute

def add_note(track, channel, pitch, time, dur, velocity):
    if dur > 0 and velocity > 0:
        midi.addNote(track, channel, pitch, time, dur - 0.02, velocity)

# === CHORD PROGRESSION ===
# Classic bossa: Cmaj7 - D7 - Dm7 - G7 (or variations)
# Using more sophisticated jazz changes

bossa_chords = [
    # Cmaj9
    {'root': 48, 'notes': [48, 52, 55, 59, 62], 'bass': 36},
    # D7b9
    {'root': 50, 'notes': [50, 54, 57, 60, 63], 'bass': 38},
    # Dm9
    {'root': 50, 'notes': [50, 53, 57, 60, 64], 'bass': 38},
    # G13
    {'root': 55, 'notes': [55, 59, 62, 65, 69], 'bass': 43},
    # Em7
    {'root': 52, 'notes': [52, 55, 59, 62], 'bass': 40},
    # A7b13
    {'root': 57, 'notes': [57, 61, 64, 67, 70], 'bass': 45},
    # Dm7
    {'root': 50, 'notes': [50, 53, 57, 60], 'bass': 38},
    # G7
    {'root': 55, 'notes': [55, 59, 62, 65], 'bass': 43},
]

bars_per_chord = 2
total_bars = 64

# === GUITAR - Classic bossa rhythm ===
# The distinctive "bossa nova beat" on guitar
for bar in range(total_bars):
    chord_idx = (bar // bars_per_chord) % len(bossa_chords)
    chord = bossa_chords[chord_idx]
    bar_start = bar * 2  # 2 beats per bar at this tempo feel

    # Bossa nova guitar pattern: syncopated with thumb on bass
    # Pattern: Bass-chord-bass-chord with syncopation
    pattern = [
        (0, [chord['notes'][0]], 0.3, 70),           # Bass note
        (0.5, chord['notes'][1:4], 0.2, 55),         # Chord strum
        (1.0, [chord['notes'][0] + 7], 0.3, 65),     # Fifth
        (1.25, chord['notes'][1:4], 0.2, 50),        # Chord
        (1.5, chord['notes'][1:4], 0.2, 55),         # Syncopated chord
    ]

    for t, notes, dur, vel in pattern:
        for note in notes:
            add_note(GUITAR, 0, note + 12, bar_start + t, dur, vel)

# === BASS - Walking with bossa feel ===
for bar in range(total_bars):
    chord_idx = (bar // bars_per_chord) % len(bossa_chords)
    chord = bossa_chords[chord_idx]
    bar_start = bar * 2

    bass_note = chord['bass']

    # Simple but groovy bass line
    bass_pattern = [
        (0, bass_note, 0.9, 80),
        (1.0, bass_note + 7, 0.5, 70),  # Fifth
        (1.5, bass_note + 5, 0.4, 65),  # Fourth
    ]

    # Variation every other bar
    if bar % 2 == 1:
        bass_pattern = [
            (0, bass_note, 0.7, 80),
            (0.75, bass_note + 12, 0.25, 60),  # Octave grace note
            (1.0, bass_note + 7, 0.9, 75),
        ]

    for t, note, dur, vel in bass_pattern:
        add_note(BASS, 1, note, bar_start + t, dur, vel)

# === PIANO - Jazz comping ===
for bar in range(8, total_bars):  # Piano enters after intro
    chord_idx = (bar // bars_per_chord) % len(bossa_chords)
    chord = bossa_chords[chord_idx]
    bar_start = bar * 2

    # Sparse, sophisticated voicings
    if random.random() < 0.7:
        # Play chord on beat
        voicing = chord['notes'][1:4]  # Skip root (bass has it)
        for note in voicing:
            vel = random.randint(45, 60)
            add_note(PIANO, 2, note + 12, bar_start + random.uniform(-0.05, 0.05),
                    random.uniform(0.8, 1.5), vel)

    if random.random() < 0.5:
        # Syncopated hit
        voicing = chord['notes'][2:5]
        for note in voicing:
            add_note(PIANO, 2, note + 12, bar_start + 1.25, 0.5, 50)

# === FLUTE - Melody (enters halfway) ===
bossa_melody = [
    # Phrase 1
    (0, 72, 1.0), (1, 74, 0.5), (1.5, 76, 0.5), (2, 79, 1.5), (3.5, 77, 0.5),
    # Phrase 2
    (4, 76, 1.0), (5, 74, 1.0), (6, 72, 0.5), (6.5, 71, 0.5), (7, 72, 1.0),
    # Phrase 3
    (8, 74, 0.75), (8.75, 76, 0.25), (9, 79, 1.5), (10.5, 81, 0.5), (11, 79, 1.0),
    # Phrase 4
    (12, 77, 0.5), (12.5, 76, 0.5), (13, 74, 0.5), (13.5, 72, 0.5), (14, 71, 2.0),
]

# Play melody in second half
for section in range(2):
    section_start = 64 + section * 32  # Bar 32 onwards

    for t, note, dur in bossa_melody:
        # Add some jazz phrasing
        offset = random.uniform(-0.05, 0.05)
        vel = random.randint(65, 80)
        add_note(FLUTE, 3, note, section_start + t + offset, dur, vel)

# === DRUMS - Light bossa percussion ===
for bar in range(total_bars):
    bar_start = bar * 2

    # Rim click on 2 (bossa nova signature)
    add_note(DRUMS, 9, 37, bar_start + 1, 0.2, 60)  # Side stick

    # Light hi-hat
    for beat in range(4):
        t = bar_start + beat * 0.5
        vel = 40 if beat % 2 == 0 else 30
        add_note(DRUMS, 9, 42, t, 0.15, vel)

    # Occasional brush swirl (represented by soft snare)
    if bar % 4 == 3:
        add_note(DRUMS, 9, 38, bar_start + 1.75, 0.2, 35)

    # Very light kick, not on every bar
    if bar % 2 == 0:
        add_note(DRUMS, 9, 36, bar_start, 0.3, 50)

# === INTRO - Just guitar and bass ===
# (Already handled by other instruments entering later)

# === ENDING ===
end_time = 128
final_chord = bossa_chords[0]  # End on Cmaj9

# Ritardando feel - spread final chord
for i, note in enumerate(final_chord['notes']):
    add_note(GUITAR, 0, note + 12, end_time - 2 + i * 0.15, 3.0, 50 + i * 5)

add_note(BASS, 1, final_chord['bass'], end_time - 2, 4.0, 70)
add_note(FLUTE, 3, 72, end_time - 2, 3.0, 60)

# Write file
with open("C:/Users/pc/Desktop/claude_hq/bossa_nova.mid", "wb") as f:
    midi.writeFile(f)

print("=" * 55)
print("BOSSA NOVA TRACK COMPLETE")
print("=" * 55)
print("Title: Sunset in Ipanema")
print("Style: Bossa Nova / Brazilian Jazz")
print("Tempo: 140 BPM (with swing feel)")
print("Duration: ~64 bars")
print()
print("Features:")
print("  - Classic bossa nova guitar rhythm")
print("  - Walking bass with bossa groove")
print("  - Jazz piano voicings")
print("  - Breezy flute melody")
print("  - Light brush drums with rim clicks")
print()
print("Influences: Joao Gilberto, Antonio Carlos Jobim, Stan Getz")
print("=" * 55)
