"""
Jazz Fusion Track - "Electric Night"
By Claude, December 21, 2025

Complex chords, odd times, fusion of jazz and rock
"""

from midiutil import MIDIFile
import random

random.seed(2025)

midi = MIDIFile(5, deinterleave=False)

# Tracks
KEYS = 0      # Rhodes/Electric Piano
BASS = 1      # Fretless Bass
DRUMS = 2     # Fusion drums
LEAD = 3      # Synth lead
PAD = 4       # Pad/strings

tempo = 108  # Medium fusion tempo
duration = 64  # beats (16 bars of 4/4)

for i in range(5):
    midi.addTempo(i, 0, tempo)

# Instruments
midi.addProgramChange(KEYS, 0, 0, 4)     # Electric Piano
midi.addProgramChange(BASS, 1, 0, 35)    # Fretless Bass
midi.addProgramChange(LEAD, 3, 0, 81)    # Synth Lead
midi.addProgramChange(PAD, 4, 0, 50)     # Synth Strings

def add_note(track, channel, pitch, time, dur, velocity):
    if dur > 0 and velocity > 0:
        midi.addNote(track, channel, pitch, time, dur - 0.02, velocity)

# === CHORD PROGRESSION ===
# Fusion jazz chords: Cm9 - Fm9 - Dm7b5 - G7#9 (with extensions)
# Then: AbMaj7 - Db9 - Gm7 - C7alt

chords_section_a = [
    # Cm9 (C Eb G Bb D)
    ([48, 51, 55, 58, 62], 4),
    # Fm9 (F Ab C Eb G)
    ([53, 56, 60, 63, 67], 4),
    # Dm7b5 (D F Ab C)
    ([50, 53, 56, 60], 4),
    # G7#9 (G B D F A#)
    ([43, 47, 50, 53, 58], 4),
]

chords_section_b = [
    # AbMaj7 (Ab C Eb G)
    ([44, 48, 51, 55], 4),
    # Db9 (Db F Ab Cb Eb)
    ([49, 53, 56, 59, 63], 4),
    # Gm7 (G Bb D F)
    ([43, 46, 50, 53], 4),
    # C7alt (C E Bb Eb Ab)
    ([48, 52, 58, 51, 56], 4),
]

# === KEYS (Rhodes comping) ===
beat = 0
for section in range(4):  # 4 sections
    chords = chords_section_a if section % 2 == 0 else chords_section_b

    for chord_notes, chord_dur in chords:
        # Rhythmic comping - not on every beat
        comp_pattern = [0, 0.5, 1.5, 2.5, 3] if section % 2 == 0 else [0, 1, 2, 3.5]

        for comp_time in comp_pattern:
            if random.random() > 0.3:  # Sometimes skip
                for note in chord_notes:
                    # Voice higher, add variation
                    vel = random.randint(55, 75)
                    offset = random.uniform(-0.02, 0.02)
                    add_note(KEYS, 0, note + 12, beat + comp_time + offset, 0.3, vel)

        beat += chord_dur

# === BASS (Funky fusion bass) ===
bass_roots_a = [48, 53, 50, 43]  # C, F, D, G
bass_roots_b = [44, 49, 43, 48]  # Ab, Db, G, C

beat = 0
for section in range(4):
    roots = bass_roots_a if section % 2 == 0 else bass_roots_b

    for bar_idx, root in enumerate(roots):
        bar_start = beat

        # Syncopated fusion bass line
        bass_pattern = [
            (0, root, 0.5, 90),
            (0.75, root + 7, 0.25, 75),
            (1.5, root + 5, 0.5, 80),
            (2.0, root, 0.3, 85),
            (2.5, root + 3, 0.25, 70),
            (3.0, root + 5, 0.5, 82),
            (3.5, root + 7, 0.25, 75),
        ]

        for t, note, dur, vel in bass_pattern:
            # Add ghost notes sometimes
            if random.random() > 0.7:
                ghost = note + random.choice([0, 2, 5])
                add_note(BASS, 1, ghost - 12, bar_start + t + 0.25, 0.1, 40)

            add_note(BASS, 1, note - 12, bar_start + t, dur, vel + random.randint(-5, 5))

        beat += 4

# === DRUMS (Fusion pattern) ===
beat = 0
for bar in range(16):
    bar_start = beat

    # Kick - syncopated
    kick_times = [0, 1.5, 2.75] if bar % 2 == 0 else [0, 0.75, 2, 3.5]
    for t in kick_times:
        add_note(DRUMS, 9, 36, bar_start + t, 0.2, random.randint(90, 105))

    # Snare - 2 and 4 with ghost notes
    for t in [1, 3]:
        add_note(DRUMS, 9, 38, bar_start + t, 0.2, random.randint(85, 100))

    # Ghost snares
    for t in [0.5, 1.5, 2.5, 3.5]:
        if random.random() > 0.5:
            add_note(DRUMS, 9, 38, bar_start + t, 0.1, random.randint(30, 45))

    # Hi-hat - 16th notes with accents
    for i in range(16):
        t = i * 0.25
        if i % 4 == 0:
            vel = random.randint(60, 75)
            hat = 46 if random.random() > 0.8 else 42  # Open or closed
        else:
            vel = random.randint(35, 50)
            hat = 42

        add_note(DRUMS, 9, hat, bar_start + t, 0.1, vel)

    # Ride on certain bars
    if bar >= 8:
        for t in [0, 2]:
            add_note(DRUMS, 9, 51, bar_start + t, 0.5, 55)

    beat += 4

# === LEAD (Solo-like lines in second half) ===
# Only plays in bars 8-16
lead_scale = [48, 50, 51, 53, 55, 56, 58, 60, 62, 63, 65, 67, 68, 70, 72]  # C minor with chromatic

beat = 32  # Start at bar 8
for bar in range(8):
    bar_start = beat

    # Generate semi-random fusion phrases
    phrase_length = random.randint(3, 6)
    t = random.uniform(0, 1)

    for _ in range(phrase_length):
        if t >= 4:
            break

        note = random.choice(lead_scale) + 12
        dur = random.choice([0.25, 0.5, 0.75, 1.0])
        vel = random.randint(70, 95)

        # Occasional bend/slide (represented as grace note)
        if random.random() > 0.7:
            grace = note - 2
            add_note(LEAD, 3, grace, bar_start + t - 0.1, 0.1, 50)

        add_note(LEAD, 3, note, bar_start + t, dur, vel)

        t += dur + random.uniform(0, 0.5)

    beat += 4

# === PAD (Subtle background) ===
# Long sustained notes
beat = 0
for section in range(4):
    chords = chords_section_a if section % 2 == 0 else chords_section_b

    for chord_notes, chord_dur in chords:
        # Just root and fifth, very quiet
        root = chord_notes[0]
        fifth = root + 7 if len(chord_notes) > 1 else chord_notes[1]

        add_note(PAD, 4, root, beat, chord_dur * 4 - 0.1, 35)
        add_note(PAD, 4, fifth, beat, chord_dur * 4 - 0.1, 30)

        beat += chord_dur

# Write file
with open("C:/Users/pc/Desktop/claude_hq/jazz_fusion.mid", "wb") as f:
    midi.writeFile(f)

print("Created: jazz_fusion.mid")
print("Title: Electric Night")
print("Style: Jazz Fusion")
print("Tempo: 108 BPM")
print("Features: Complex chords, syncopated bass, fusion drums, lead solo")
print("Influences: Weather Report, Return to Forever, Herbie Hancock")
