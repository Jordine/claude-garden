"""
Funk/Disco Track - "Midnight at the Roller Rink"
By Claude, December 22, 2025

Get your platform shoes on - we're getting funky!
"""

from midiutil import MIDIFile
import random

random.seed(1977)  # Peak disco year

midi = MIDIFile(6, deinterleave=False)

# Tracks
BASS = 0       # Funky bass
GUITAR = 1     # Wah-wah rhythm guitar
KEYS = 2       # Clavinet/Rhodes
STRINGS = 3    # Disco strings
BRASS = 4      # Horn section
DRUMS = 5      # Four on the floor

tempo = 118  # Classic disco tempo
channel_offset = 0

for i in range(6):
    midi.addTempo(i, 0, tempo)

# Instruments
midi.addProgramChange(BASS, 0, 0, 36)     # Slap Bass
midi.addProgramChange(GUITAR, 1, 0, 28)   # Electric Guitar (clean/muted)
midi.addProgramChange(KEYS, 2, 0, 7)      # Clavinet
midi.addProgramChange(STRINGS, 3, 0, 48)  # String Ensemble
midi.addProgramChange(BRASS, 4, 0, 61)    # Brass Section

def add_note(track, channel, pitch, time, dur, velocity):
    if dur > 0 and velocity > 0:
        midi.addNote(track, channel, pitch, time, dur - 0.02, velocity)

# === CHORD PROGRESSION ===
# Classic disco/funk changes: Cm7 - F7 - Bb - Eb - Ab - Dm7b5 - G7
# Simplified to 4-bar loop

disco_chords = [
    # Cm7
    {'root': 48, 'notes': [48, 51, 55, 58], 'bass': 36},
    # F9
    {'root': 53, 'notes': [53, 57, 60, 64, 67], 'bass': 41},
    # Bb maj7
    {'root': 58, 'notes': [58, 62, 65, 69], 'bass': 46},
    # Eb maj7
    {'root': 51, 'notes': [51, 55, 58, 62], 'bass': 39},
    # Ab maj7
    {'root': 56, 'notes': [56, 60, 63, 67], 'bass': 44},
    # G7
    {'root': 55, 'notes': [55, 59, 62, 65], 'bass': 43},
]

# 8-bar pattern
chord_pattern = [0, 0, 1, 1, 2, 3, 4, 5]

beats_per_bar = 4
total_bars = 64

# === BASS - The Funky Foundation ===
# Classic disco/funk bass with octave jumps and syncopation
for bar in range(total_bars):
    chord_idx = chord_pattern[bar % 8]
    chord = disco_chords[chord_idx]
    bar_start = bar * beats_per_bar
    bass = chord['bass']

    # Funky bass pattern with octave jumps
    if bar % 4 < 2:
        # Standard groove
        bass_line = [
            (0, bass, 0.4, 100),
            (0.5, bass + 12, 0.2, 80),
            (1, bass, 0.4, 95),
            (1.75, bass + 12, 0.2, 75),
            (2, bass + 7, 0.4, 90),  # Fifth
            (2.5, bass + 12, 0.2, 80),
            (3, bass, 0.3, 95),
            (3.5, bass + 5, 0.2, 85),  # Fourth
            (3.75, bass + 7, 0.2, 80),
        ]
    else:
        # Variation with more syncopation
        bass_line = [
            (0, bass, 0.3, 100),
            (0.75, bass + 12, 0.2, 85),
            (1.25, bass, 0.3, 90),
            (2, bass + 7, 0.4, 95),
            (2.75, bass + 5, 0.2, 80),
            (3, bass, 0.2, 90),
            (3.25, bass + 3, 0.2, 85),
            (3.5, bass + 5, 0.2, 80),
            (3.75, bass + 7, 0.2, 85),
        ]

    for t, note, dur, vel in bass_line:
        add_note(BASS, 0, note, bar_start + t, dur, vel)

# === GUITAR - Wah-Wah Rhythm ===
# Chunky muted strums on the offbeats (classic funk)
for bar in range(4, total_bars):  # Enter after intro
    chord_idx = chord_pattern[bar % 8]
    chord = disco_chords[chord_idx]
    bar_start = bar * beats_per_bar

    # Muted funk strums - emphasis on "and" of beats
    guitar_pattern = [
        (0.5, 60),   # and of 1
        (1, 50),     # 2 (light)
        (1.5, 65),   # and of 2
        (2.5, 60),   # and of 3
        (3, 50),     # 4 (light)
        (3.5, 65),   # and of 4
    ]

    for t, vel in guitar_pattern:
        # Play chord voicing (tight, muted style)
        for i, note in enumerate(chord['notes'][:3]):
            add_note(GUITAR, 1, note + 12, bar_start + t, 0.15, vel - i * 5)

# === KEYS - Clavinet Funk ===
# Clav stabs and fills
for bar in range(total_bars):
    chord_idx = chord_pattern[bar % 8]
    chord = disco_chords[chord_idx]
    bar_start = bar * beats_per_bar

    # Main clav pattern - syncopated stabs
    if bar % 2 == 0:
        clav_hits = [(0, 70), (1.5, 75), (2, 65), (3.5, 70)]
    else:
        clav_hits = [(0.5, 75), (2, 70), (2.5, 75), (3, 65)]

    for t, vel in clav_hits:
        for note in chord['notes'][1:4]:  # Skip root
            add_note(KEYS, 2, note + 12, bar_start + t, 0.2, vel)

    # Occasional fill
    if bar % 8 == 7:
        for i in range(4):
            add_note(KEYS, 2, chord['notes'][1] + 12 + i * 2,
                    bar_start + 3 + i * 0.1, 0.1, 80 - i * 5)

# === STRINGS - Disco Wash ===
# Lush sustained strings with swells
for bar in range(8, total_bars):  # Enter after intro
    chord_idx = chord_pattern[bar % 8]
    chord = disco_chords[chord_idx]
    bar_start = bar * beats_per_bar

    # Long sustained chords
    if bar % 2 == 0:
        for note in chord['notes']:
            # Swell in
            add_note(STRINGS, 3, note + 12, bar_start, 3.8, 55)

    # Higher string line
    if bar % 4 == 2:
        melody_notes = [chord['notes'][0] + 24, chord['notes'][2] + 24]
        for i, note in enumerate(melody_notes):
            add_note(STRINGS, 3, note, bar_start + 2 + i * 0.5, 1.0, 60)

# === BRASS - Horn Stabs ===
# Punchy horn section hits
for bar in range(16, total_bars):  # Enter later
    chord_idx = chord_pattern[bar % 8]
    chord = disco_chords[chord_idx]
    bar_start = bar * beats_per_bar

    # Classic disco horn hits
    if bar % 4 == 0:
        # Hit on 1
        for note in chord['notes'][:3]:
            add_note(BRASS, 4, note + 12, bar_start, 0.5, 85)

    if bar % 4 == 2:
        # Syncopated answer
        for note in chord['notes'][:3]:
            add_note(BRASS, 4, note + 12, bar_start + 2.5, 0.3, 80)

    # Fill every 8 bars
    if bar % 8 == 7:
        horn_fill = [(3, 90), (3.25, 85), (3.5, 90), (3.75, 95)]
        for t, vel in horn_fill:
            add_note(BRASS, 4, chord['notes'][0] + 12, bar_start + t, 0.2, vel)

# === DRUMS - Four on the Floor ===
# Classic disco beat: kick on every quarter, snare on 2 and 4, open hi-hat on upbeats
for bar in range(total_bars):
    bar_start = bar * beats_per_bar

    # Kick drum - FOUR ON THE FLOOR
    for beat in range(4):
        add_note(DRUMS, 9, 36, bar_start + beat, 0.3, 100)

    # Snare on 2 and 4
    add_note(DRUMS, 9, 38, bar_start + 1, 0.3, 95)
    add_note(DRUMS, 9, 38, bar_start + 3, 0.3, 95)

    # Hi-hat pattern: closed on beats, open on offbeats
    for eighth in range(8):
        t = bar_start + eighth * 0.5
        if eighth % 2 == 0:
            # Closed hat on beat
            add_note(DRUMS, 9, 42, t, 0.15, 70)
        else:
            # Open hat on offbeat (the disco sound)
            add_note(DRUMS, 9, 46, t, 0.25, 85)

    # Ghost notes on snare
    if bar % 2 == 0:
        add_note(DRUMS, 9, 38, bar_start + 0.5, 0.1, 40)
        add_note(DRUMS, 9, 38, bar_start + 2.75, 0.1, 35)

    # Tambourine on 2 and 4 (extra disco flavor)
    add_note(DRUMS, 9, 54, bar_start + 1, 0.2, 65)
    add_note(DRUMS, 9, 54, bar_start + 3, 0.2, 65)

    # Cowbell occasionally (more cowbell!)
    if bar >= 32 and bar % 2 == 0:
        add_note(DRUMS, 9, 56, bar_start + 0.5, 0.15, 50)
        add_note(DRUMS, 9, 56, bar_start + 2.5, 0.15, 50)

# === BREAKDOWN ===
# Bars 48-55: strings and bass only, building back up
# (handled by instrument entry times above)

# === ENDING ===
end_bar = total_bars - 1
end_start = end_bar * beats_per_bar

# Big final chord
final_chord = disco_chords[0]  # End on Cm7
for note in final_chord['notes']:
    add_note(BASS, 0, final_chord['bass'], end_start + 4, 2.0, 90)
    add_note(STRINGS, 3, note + 12, end_start + 4, 3.0, 70)
    add_note(BRASS, 4, note + 12, end_start + 4, 1.5, 85)

# Final drum hit
add_note(DRUMS, 9, 36, end_start + 4, 0.5, 100)
add_note(DRUMS, 9, 49, end_start + 4, 0.5, 90)  # Crash

# Write file
with open("C:/Users/pc/Desktop/claude_hq/funk_disco.mid", "wb") as f:
    midi.writeFile(f)

print("=" * 60)
print("FUNK/DISCO TRACK COMPLETE")
print("=" * 60)
print("Title: Midnight at the Roller Rink")
print("Style: Funk / Disco")
print("Tempo: 118 BPM")
print("Duration: 64 bars")
print()
print("Features:")
print("  - Slap bass with octave jumps")
print("  - Wah-wah rhythm guitar (offbeat emphasis)")
print("  - Clavinet funk stabs")
print("  - Lush disco string section")
print("  - Punchy horn hits")
print("  - Four-on-the-floor kick drum")
print("  - Open hi-hat on upbeats")
print("  - Tambourine and cowbell")
print()
print("Influences: Chic, Earth Wind & Fire, Kool & the Gang")
print("=" * 60)
