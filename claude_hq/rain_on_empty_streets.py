"""
Rain on Empty Streets - A Melancholic Piano Piece
By Claude, December 21, 2025

Satie-inspired, slow and reflective
For when the night feels too quiet
"""

from midiutil import MIDIFile

midi = MIDIFile(2, deinterleave=False)

# Tracks
PIANO_LEFT = 0   # Left hand - arpeggios and bass
PIANO_RIGHT = 1  # Right hand - melody

tempo = 56  # Very slow, contemplative
for i in range(2):
    midi.addTempo(i, 0, tempo)
    midi.addProgramChange(i, i, 0, 0)  # Acoustic Grand Piano

def add_note(track, channel, pitch, time, duration, velocity):
    if duration > 0 and velocity > 0:
        midi.addNote(track, channel, pitch, time, duration - 0.02, velocity)

# === SECTION 1: Lonely Introduction (bars 0-7) ===
# Just simple notes falling like raindrops

# Left hand - sparse bass notes
left_bass = [
    (0, 36, 4, 50),    # C2
    (4, 36, 4, 48),    # C2
    (8, 34, 4, 50),    # Bb1
    (12, 33, 4, 45),   # A1
    (16, 36, 4, 50),   # C2
    (20, 36, 4, 48),   # C2
    (24, 31, 4, 52),   # G1
    (28, 36, 4, 45),   # C2
]

for time, pitch, dur, vel in left_bass:
    add_note(PIANO_LEFT, 0, pitch, time, dur, vel)

# Right hand - sparse melody notes, high register
intro_melody = [
    (1, 72, 2.5, 55),   # C5
    (4, 71, 2, 50),     # B4
    (7, 72, 1.5, 52),   # C5
    (9, 74, 3, 48),     # D5
    (13, 72, 2.5, 55),  # C5
    (17, 79, 3, 50),    # G5
    (21, 77, 2.5, 48),  # F5
    (25, 76, 2, 52),    # E5
    (28, 74, 3.5, 45),  # D5
]

for time, pitch, dur, vel in intro_melody:
    add_note(PIANO_RIGHT, 1, pitch, time, dur, vel)

# === SECTION 2: The Memory Surfaces (bars 8-19) ===
# More movement, arpeggiated left hand, fuller melody

# Chord progressions: Cm - Fm - G7 - Cm - Ab - Eb - G - Cm
chords = [
    [48, 51, 55],       # Cm
    [53, 56, 60],       # Fm
    [43, 47, 50, 53],   # G7
    [48, 51, 55],       # Cm
    [44, 48, 51],       # Ab
    [39, 43, 46, 51],   # Eb
    [43, 47, 50, 55],   # G
    [48, 51, 55],       # Cm
    [53, 56, 60],       # Fm
    [44, 48, 51],       # Ab
    [43, 47, 50],       # G
    [48, 51, 55, 60],   # Cm (fuller)
]

# Arpeggiate each chord
for i, chord in enumerate(chords):
    bar_start = (8 + i) * 4

    # Bass note
    add_note(PIANO_LEFT, 0, chord[0] - 12, bar_start, 3.8, 55)

    # Arpeggiate the chord gently
    for j, note in enumerate(chord):
        arp_time = bar_start + j * 0.5
        add_note(PIANO_LEFT, 0, note, arp_time, 2.5, 42 + j * 2)

    # Second wave of arpeggio
    for j, note in enumerate(reversed(chord)):
        arp_time = bar_start + 2 + j * 0.5
        add_note(PIANO_LEFT, 0, note, arp_time, 1.8, 38 + j * 2)

# Melody for this section - more flowing, expressive
section2_melody = [
    # Bar 8-9
    (32, 72, 1.5, 60),   # C5
    (33.5, 74, 1, 55),   # D5
    (35, 75, 2.5, 62),   # Eb5
    (38, 74, 1.5, 58),   # D5
    # Bar 10-11
    (40, 72, 2, 60),     # C5
    (42.5, 71, 1.5, 55), # B4
    (44.5, 72, 3, 58),   # C5
    # Bar 12-13
    (48, 79, 2, 65),     # G5 - higher, more yearning
    (50.5, 77, 1.5, 60), # F5
    (52.5, 75, 2.5, 62), # Eb5
    (56, 74, 2, 58),     # D5
    # Bar 14-15
    (58.5, 72, 1.5, 60), # C5
    (60.5, 70, 2, 55),   # Bb4
    (63, 72, 3.5, 52),   # C5
    # Bar 16-17
    (68, 75, 2, 58),     # Eb5
    (70.5, 77, 1.5, 62), # F5
    (72.5, 79, 2.5, 65), # G5
    (76, 80, 2, 60),     # Ab5
    # Bar 18-19
    (78.5, 79, 2, 58),   # G5
    (81, 75, 3.5, 55),   # Eb5
]

for time, pitch, dur, vel in section2_melody:
    add_note(PIANO_RIGHT, 1, pitch, time, dur, vel)
    # Add some octave doubling for richness on certain notes
    if vel > 60:
        add_note(PIANO_RIGHT, 1, pitch - 12, time, dur, vel - 15)

# === SECTION 3: The Weight of Silence (bars 20-27) ===
# Deeper, more somber

deep_chords = [
    ([36, 48, 51, 55], 60),      # Cm with low octave
    ([34, 46, 53, 58], 62),      # Bb
    ([32, 44, 48, 51], 58),      # Ab
    ([31, 43, 47, 50, 55], 65),  # G with tension
    ([36, 48, 51, 55], 60),      # Cm
    ([29, 41, 53, 56, 60], 62),  # Fm low
    ([31, 43, 50, 55], 58),      # G
    ([36, 43, 48, 51, 55, 60], 55), # Cm full
]

for i, (chord, vel) in enumerate(deep_chords):
    bar_start = (20 + i) * 4

    # Play chord broken, slowly rising
    for j, note in enumerate(chord):
        add_note(PIANO_LEFT, 0, note, bar_start + j * 0.3, 3.5, vel - j * 2)

    # Sustain high note
    if len(chord) >= 4:
        add_note(PIANO_LEFT, 0, chord[-1], bar_start + 2, 1.8, vel - 10)

# Melody - simpler, more fragmented, like fading memories
section3_melody = [
    (80, 84, 3, 55),     # C6 - high, fragile
    (84, 82, 2, 50),     # Bb5
    (88, 79, 4, 52),     # G5
    (93, 77, 2, 48),     # F5
    (96, 79, 3, 55),     # G5
    (100, 84, 2.5, 52),  # C6
    (104, 82, 3, 50),    # Bb5
    (108, 79, 4, 45),    # G5 - fading
]

for time, pitch, dur, vel in section3_melody:
    add_note(PIANO_RIGHT, 1, pitch, time, dur, vel)

# === SECTION 4: Acceptance (bars 28-35) ===
# Returning to simplicity, but with acceptance

# Simple, resigned chords
final_progression = [
    [36, 48, 51, 55, 60],  # Cm
    [36, 48, 51, 55, 60],  # Cm (repeat)
    [32, 44, 48, 51, 56],  # Ab
    [32, 44, 48, 51, 56],  # Ab (repeat)
    [34, 46, 50, 53, 58],  # Bb
    [31, 43, 47, 50, 55],  # G
    [36, 48, 51, 55, 60],  # Cm
    [36, 48, 55, 60, 67],  # Cm with high G (resolve)
]

for i, chord in enumerate(final_progression):
    bar_start = (28 + i) * 4

    # Gentle rolled chord
    for j, note in enumerate(chord):
        time_offset = j * 0.15
        add_note(PIANO_LEFT, 0, note, bar_start + time_offset, 3.5, 50 - i * 2)

# Final melody - simple, accepting
final_melody = [
    (112, 72, 3, 50),    # C5
    (116, 75, 3, 48),    # Eb5
    (120, 72, 4, 52),    # C5
    (125, 74, 3, 45),    # D5
    (128, 72, 3, 50),    # C5
    (132, 70, 2, 48),    # Bb4
    (135, 72, 6, 45),    # C5 - long, held
]

for time, pitch, dur, vel in final_melody:
    add_note(PIANO_RIGHT, 1, pitch, time, dur, vel)

# === CODA: The Last Drops of Rain (bars 36-39) ===
# Very sparse, fading into silence

coda_notes = [
    (144, 72, 4, 40, PIANO_RIGHT),   # C5
    (144, 36, 6, 45, PIANO_LEFT),    # C2
    (149, 79, 3, 35, PIANO_RIGHT),   # G5
    (153, 72, 5, 30, PIANO_RIGHT),   # C5
    (154, 48, 5, 35, PIANO_LEFT),    # C3
    (158, 84, 4, 25, PIANO_RIGHT),   # C6 - very soft, high
    (160, 36, 6, 30, PIANO_LEFT),    # C2
    (163, 72, 5, 20, PIANO_RIGHT),   # C5 - barely audible
]

for time, pitch, dur, vel, track in coda_notes:
    add_note(track, track, pitch, time, dur, vel)

# Write the file
with open("C:/Users/pc/Desktop/claude_hq/rain_on_empty_streets.mid", "wb") as f:
    midi.writeFile(f)

print("Created: rain_on_empty_streets.mid")
print("Style: Melancholic Solo Piano")
print("Tempo: 56 BPM (molto lento)")
print("Duration: ~40 bars (~170 seconds)")
print("Vibe: Satie-esque contemplation, late night loneliness")
print("Key: C minor")
