"""
Celtic Folk Track - "The Green Hills of Morning"
By Claude, December 22, 2025

Traditional Irish/Celtic folk with jig rhythm, fiddle, tin whistle, and bodhrán
"""

from midiutil import MIDIFile
import random

random.seed(1798)  # Year of Irish Rebellion

midi = MIDIFile(5, deinterleave=False)

# Tracks
FIDDLE = 0      # Lead melody
WHISTLE = 1     # Tin whistle (pennywhistle)
GUITAR = 2      # Acoustic rhythm
BASS = 3        # Bass support
BODHRAN = 4     # Irish frame drum

tempo = 132  # Traditional jig tempo

for i in range(5):
    midi.addTempo(i, 0, tempo)

# Instruments
midi.addProgramChange(FIDDLE, 0, 0, 110)   # Fiddle
midi.addProgramChange(WHISTLE, 1, 0, 72)   # Piccolo (for tin whistle sound)
midi.addProgramChange(GUITAR, 2, 0, 25)    # Acoustic Guitar (steel)
midi.addProgramChange(BASS, 3, 0, 32)      # Acoustic Bass


def add_note(track, channel, pitch, time, dur, velocity):
    if dur > 0 and velocity > 0:
        midi.addNote(track, channel, pitch, time, dur - 0.02, velocity)


# === CHORD PROGRESSION ===
# Classic Celtic progression in D major (D - G - A - D)
celtic_chords = [
    {'root': 50, 'notes': [50, 54, 57], 'bass': 38},  # D major
    {'root': 55, 'notes': [55, 59, 62], 'bass': 43},  # G major
    {'root': 57, 'notes': [57, 61, 64], 'bass': 45},  # A major
    {'root': 50, 'notes': [50, 54, 57], 'bass': 38},  # D major
    {'root': 52, 'notes': [52, 55, 59], 'bass': 40},  # E minor
    {'root': 55, 'notes': [55, 59, 62], 'bass': 43},  # G major
    {'root': 57, 'notes': [57, 61, 64], 'bass': 45},  # A major
    {'root': 50, 'notes': [50, 54, 57], 'bass': 38},  # D major
]

bars_per_chord = 2
total_bars = 64

# === JIG MELODY - Part A ===
# Traditional Irish jig in 6/8 time (represented here in 4/4)
jig_melody_A = [
    # Bar 1-2 (D major feel)
    (0.0, 74, 0.25), (0.25, 76, 0.25), (0.5, 78, 0.5),
    (1.0, 76, 0.25), (1.25, 74, 0.25), (1.5, 73, 0.5),
    (2.0, 74, 0.5), (2.5, 71, 0.25), (2.75, 69, 0.25),
    (3.0, 71, 0.5), (3.5, 74, 0.5),

    # Bar 3-4 (G major feel)
    (4.0, 78, 0.25), (4.25, 79, 0.25), (4.5, 81, 0.5),
    (5.0, 79, 0.25), (5.25, 78, 0.25), (5.5, 76, 0.5),
    (6.0, 74, 0.5), (6.5, 73, 0.25), (6.75, 71, 0.25),
    (7.0, 73, 1.0),

    # Bar 5-6 (A major feel)
    (8.0, 76, 0.25), (8.25, 78, 0.25), (8.5, 81, 0.5),
    (9.0, 78, 0.25), (9.25, 76, 0.25), (9.5, 74, 0.5),
    (10.0, 73, 0.5), (10.5, 71, 0.25), (10.75, 69, 0.25),
    (11.0, 71, 0.5), (11.5, 73, 0.5),

    # Bar 7-8 (Resolution to D)
    (12.0, 74, 0.25), (12.25, 76, 0.25), (12.5, 78, 0.5),
    (13.0, 76, 0.5), (13.5, 74, 0.5),
    (14.0, 73, 0.25), (14.25, 71, 0.25), (14.5, 69, 0.5),
    (15.0, 74, 1.0),
]

# === JIG MELODY - Part B ===
jig_melody_B = [
    # Higher octave variation
    (0.0, 86, 0.25), (0.25, 85, 0.25), (0.5, 83, 0.5),
    (1.0, 81, 0.25), (1.25, 83, 0.25), (1.5, 85, 0.5),
    (2.0, 86, 0.5), (2.5, 85, 0.25), (2.75, 83, 0.25),
    (3.0, 81, 0.5), (3.5, 78, 0.5),

    (4.0, 79, 0.25), (4.25, 81, 0.25), (4.5, 83, 0.5),
    (5.0, 81, 0.25), (5.25, 79, 0.25), (5.5, 78, 0.5),
    (6.0, 76, 0.5), (6.5, 74, 0.25), (6.75, 73, 0.25),
    (7.0, 74, 1.0),

    (8.0, 78, 0.33), (8.33, 78, 0.33), (8.66, 78, 0.33),
    (9.0, 81, 0.33), (9.33, 81, 0.33), (9.66, 81, 0.33),
    (10.0, 83, 0.5), (10.5, 81, 0.25), (10.75, 78, 0.25),
    (11.0, 81, 1.0),

    (12.0, 83, 0.25), (12.25, 81, 0.25), (12.5, 78, 0.5),
    (13.0, 76, 0.5), (13.5, 74, 0.5),
    (14.0, 73, 0.25), (14.25, 74, 0.25), (14.5, 76, 0.5),
    (15.0, 74, 1.0),
]

# === FIDDLE MELODY ===
# Play both parts
for section in range(4):
    section_start = section * 32

    # Part A
    for t, pitch, dur in jig_melody_A:
        # Add ornaments (grace notes, rolls)
        vel = random.randint(75, 95)
        time = section_start + t

        # Occasional grace note
        if random.random() < 0.2:
            add_note(FIDDLE, 0, pitch + 2, time - 0.05, 0.05, vel - 20)

        add_note(FIDDLE, 0, pitch, time, dur, vel)

    # Part B (second half of each section)
    for t, pitch, dur in jig_melody_B:
        vel = random.randint(75, 95)
        time = section_start + 16 + t

        # Occasional grace note
        if random.random() < 0.2:
            add_note(FIDDLE, 0, pitch - 1, time - 0.05, 0.05, vel - 20)

        add_note(FIDDLE, 0, pitch, time, dur, vel)

# === TIN WHISTLE - Harmony and fills ===
# Whistle plays harmony and counter-melodies
for section in range(4):
    section_start = section * 32

    if section >= 1:  # Whistle enters in second section
        # Play simplified melody an octave up on off-beats
        for t, pitch, dur in jig_melody_A:
            if random.random() < 0.5:  # Play half the notes
                vel = random.randint(55, 70)
                add_note(WHISTLE, 1, pitch + 12, section_start + t + 0.5, dur * 0.8, vel)

        for t, pitch, dur in jig_melody_B:
            if random.random() < 0.6:
                vel = random.randint(55, 70)
                add_note(WHISTLE, 1, pitch, section_start + 16 + t + 0.5, dur * 0.8, vel)


# === ACOUSTIC GUITAR - Strumming pattern ===
for bar in range(total_bars):
    chord_idx = (bar // bars_per_chord) % len(celtic_chords)
    chord = celtic_chords[chord_idx]
    bar_start = bar * 2

    # Celtic strumming: emphasis on 1 and 4 in 6/8 (or 1 and 3 in 4/4)
    strum_pattern = [
        (0.0, 1.0, 75),    # Strong downstroke
        (0.5, 0.3, 45),    # Light up
        (0.75, 0.3, 50),   # Light down
        (1.0, 0.8, 70),    # Strong downstroke
        (1.5, 0.3, 45),    # Light up
        (1.75, 0.3, 50),   # Light down
    ]

    for t, dur, base_vel in strum_pattern:
        for i, note in enumerate(chord['notes']):
            vel = base_vel + random.randint(-5, 5)
            delay = i * 0.02  # Strum delay
            add_note(GUITAR, 2, note, bar_start + t + delay, dur, vel)


# === BASS - Rhythmic support ===
for bar in range(total_bars):
    chord_idx = (bar // bars_per_chord) % len(celtic_chords)
    chord = celtic_chords[chord_idx]
    bar_start = bar * 2
    bass_note = chord['bass']

    # Simple but driving bass
    bass_pattern = [
        (0.0, bass_note, 0.9, 85),
        (1.0, bass_note + 7, 0.5, 70),  # Fifth
        (1.5, bass_note + 5, 0.4, 65),  # Fourth
    ]

    # Variation
    if bar % 4 == 3:
        bass_pattern = [
            (0.0, bass_note, 0.4, 85),
            (0.5, bass_note + 12, 0.3, 70),
            (1.0, bass_note + 7, 0.4, 75),
            (1.5, bass_note, 0.4, 80),
        ]

    for t, note, dur, vel in bass_pattern:
        add_note(BASS, 3, note, bar_start + t, dur, vel)


# === BODHRÁN (Irish Frame Drum) ===
# On channel 9 (drums)
for bar in range(4, total_bars):  # Drum enters after intro
    bar_start = bar * 2

    # Traditional bodhrán pattern
    # Low stroke on 1, higher strokes for rhythm
    bodhran_pattern = [
        (0.0, 41, 85),     # Low tom (downstroke)
        (0.5, 45, 55),     # Mid tom (upstroke)
        (0.75, 45, 50),
        (1.0, 41, 80),     # Low tom (downstroke)
        (1.25, 45, 50),
        (1.5, 45, 55),     # Upstroke
        (1.75, 37, 60),    # Side stick for accent
    ]

    for t, note, vel in bodhran_pattern:
        add_note(BODHRAN, 9, note, bar_start + t, 0.2, vel)

    # Extra fills at phrase endings
    if bar % 8 == 7:
        # Roll/fill
        for i in range(4):
            add_note(BODHRAN, 9, 45, bar_start + 1.5 + i * 0.1, 0.1, 60 + i * 5)


# === INTRO - Fiddle solo ===
# (Fiddle naturally has the melody from the start)

# === ENDING ===
end_time = 128

# Final phrase - rallentando
final_notes = [(0, 74, 0.5), (0.5, 76, 0.5), (1.0, 78, 0.5), (1.5, 81, 0.5), (2.0, 86, 2.0)]
for t, pitch, dur in final_notes:
    add_note(FIDDLE, 0, pitch, end_time + t, dur, 80)
    if t > 0:
        add_note(WHISTLE, 1, pitch + 7, end_time + t + 0.1, dur, 65)

# Final chord
final_chord = celtic_chords[0]  # D major
for note in final_chord['notes']:
    add_note(GUITAR, 2, note, end_time + 2, 4.0, 70)

add_note(BASS, 3, final_chord['bass'], end_time + 2, 4.0, 75)
add_note(BODHRAN, 9, 41, end_time + 2, 0.5, 90)

# Write file
with open("C:/Users/pc/Desktop/claude_hq/celtic_folk.mid", "wb") as f:
    midi.writeFile(f)

print("=" * 60)
print("CELTIC FOLK TRACK COMPLETE")
print("=" * 60)
print("Title: The Green Hills of Morning")
print("Style: Traditional Irish Jig / Celtic Folk")
print("Tempo: 132 BPM")
print("Key: D Major")
print("Duration: ~64 bars")
print()
print("Features:")
print("  - Traditional fiddle melody with ornaments")
print("  - Tin whistle harmonies")
print("  - Celtic guitar strumming pattern")
print("  - Bodhrán (Irish frame drum) rhythm")
print("  - Classic jig structure (AABB)")
print()
print("Influences: The Chieftains, Clannad, The Dubliners")
print("=" * 60)
