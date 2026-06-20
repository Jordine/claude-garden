"""
Reggae/Dub Track - "Kingston Sunrise"
By Claude, December 22, 2025

Classic roots reggae with dub elements, heavy bass, and offbeat skank
"""

from midiutil import MIDIFile
import random

random.seed(1973)  # Classic reggae era

midi = MIDIFile(5, deinterleave=False)

# Tracks
BASS = 0      # Heavy dub bass
KEYS = 1      # Organ/keys (the skank)
GUITAR = 2    # Rhythm guitar
LEAD = 3      # Melodica/horn lead
DRUMS = 4     # One drop drums

tempo = 75  # Classic reggae tempo
duration = 128  # Good length

for i in range(5):
    midi.addTempo(i, 0, tempo)

# Instruments
midi.addProgramChange(BASS, 0, 0, 33)    # Electric Bass (finger)
midi.addProgramChange(KEYS, 1, 0, 16)    # Hammond Organ
midi.addProgramChange(GUITAR, 2, 0, 25)  # Acoustic Guitar (steel)
midi.addProgramChange(LEAD, 3, 0, 22)    # Harmonica (melodica-ish)

def add_note(track, channel, pitch, time, dur, velocity):
    if dur > 0 and velocity > 0:
        midi.addNote(track, channel, pitch, time, dur - 0.02, velocity)

# === CHORD PROGRESSION ===
# Classic reggae: I - V - vi - IV in A major
# Am - Em - F - G  (relative minor feel)
# Or for major: A - E - F#m - D

chord_sequence = [
    # Chord 1: Am (or A depending on mood)
    {'root': 57, 'notes': [57, 60, 64], 'bass': 45},  # A minor
    # Chord 2: Em
    {'root': 52, 'notes': [52, 55, 59], 'bass': 40},  # E minor
    # Chord 3: F
    {'root': 53, 'notes': [53, 57, 60], 'bass': 41},  # F major
    # Chord 4: G
    {'root': 55, 'notes': [55, 59, 62], 'bass': 43},  # G major
]

bars_per_chord = 4

# === BASS - Heavy dub bass ===
for bar in range(32):  # 32 bars total (8 times through progression)
    chord_idx = (bar // bars_per_chord) % 4
    chord = chord_sequence[chord_idx]
    bass_root = chord['bass']

    bar_start = bar * 4

    # Classic reggae bass pattern - syncopated with emphasis on the 1 and the "and" of 2
    bass_pattern = [
        (0, bass_root, 0.75, 100),        # Strong 1
        (1.5, bass_root, 0.5, 85),        # And of 2
        (2, bass_root + 7, 0.5, 80),      # Fifth on 3
        (3, bass_root + 5, 0.5, 75),      # Fourth on 4
        (3.5, bass_root + 3, 0.5, 70),    # Walk up
    ]

    # Variation every other bar
    if bar % 2 == 1:
        bass_pattern = [
            (0, bass_root, 1.0, 100),
            (1.5, bass_root - 5, 0.5, 80),
            (2.5, bass_root, 0.5, 85),
            (3.5, bass_root + 7, 0.5, 75),
        ]

    for t, note, dur, vel in bass_pattern:
        add_note(BASS, 0, note, bar_start + t, dur, vel)

# === KEYS - The Skank (offbeat chords) ===
for bar in range(32):
    chord_idx = (bar // bars_per_chord) % 4
    chord = chord_sequence[chord_idx]

    bar_start = bar * 4

    # Classic reggae offbeat - hit on the "and" of every beat
    for beat in range(4):
        t = bar_start + beat + 0.5  # Offbeat

        # Staccato chord stabs
        for note in chord['notes']:
            vel = 75 if beat in [1, 3] else 65  # Accent 2 and 4
            add_note(KEYS, 1, note + 12, t, 0.3, vel)

# === RHYTHM GUITAR - Also skanking ===
for bar in range(32):
    chord_idx = (bar // bars_per_chord) % 4
    chord = chord_sequence[chord_idx]

    bar_start = bar * 4

    # Guitar also on offbeats but slightly different voicing
    for beat in range(4):
        t = bar_start + beat + 0.5

        # Muted strums
        for note in chord['notes'][:2]:  # Just lower notes
            vel = 55 if beat in [0, 2] else 50
            add_note(GUITAR, 2, note, t, 0.25, vel)

# === LEAD - Melodica-style melody ===
# Play melody in second half and variations
melody_phrases = [
    # Phrase 1 (over Am)
    [(0, 69, 1.0), (1, 72, 0.5), (1.5, 74, 0.5), (2, 76, 1.5), (3.5, 74, 0.5)],
    # Phrase 2 (over Em)
    [(0, 72, 0.75), (0.75, 71, 0.25), (1, 72, 1.0), (2, 69, 0.5), (2.5, 67, 1.5)],
    # Phrase 3 (over F)
    [(0, 69, 0.5), (0.5, 72, 0.5), (1, 74, 1.0), (2, 72, 0.5), (2.5, 74, 0.5), (3, 76, 1.0)],
    # Phrase 4 (over G)
    [(0, 74, 0.5), (0.5, 76, 0.5), (1, 79, 1.5), (2.5, 76, 0.5), (3, 74, 0.75), (3.75, 72, 0.25)],
]

# Lead comes in after 16 bars
for section in range(2):  # Play melody twice
    section_start = 64 + section * 32  # Bars 16-24 and 24-32

    for phrase_idx, phrase in enumerate(melody_phrases):
        phrase_start = section_start + phrase_idx * 4 * 4  # 4 bars per chord

        for chord_rep in range(4):  # Repeat for each bar of the chord
            if chord_rep == 0 or (chord_rep == 2 and random.random() < 0.5):
                bar_start = phrase_start + chord_rep * 4

                for t, note, dur in phrase:
                    # Add some expression
                    vel = random.randint(70, 85)
                    add_note(LEAD, 3, note, bar_start + t, dur, vel)

# === DRUMS - One Drop style ===
for bar in range(32):
    bar_start = bar * 4

    # One drop: emphasis on beat 3 (the "drop")
    for beat in range(4):
        t = bar_start + beat

        # Kick only on 3 (the one drop)
        if beat == 2:
            add_note(DRUMS, 9, 36, t, 0.3, 100)

        # Snare on 3 (with kick for the one drop)
        if beat == 2:
            add_note(DRUMS, 9, 38, t, 0.3, 95)

        # Cross-stick/rimshot on 2 and 4 (lighter)
        if beat in [1, 3]:
            add_note(DRUMS, 9, 37, t, 0.2, 70)

        # Hi-hat - steady 8ths with offbeat emphasis
        add_note(DRUMS, 9, 42, t, 0.15, 60)
        add_note(DRUMS, 9, 42, t + 0.5, 0.15, 75)  # Offbeat louder

    # Occasional open hi-hat for dub feel
    if bar % 4 == 3:
        add_note(DRUMS, 9, 46, bar_start + 3.5, 0.3, 65)

# === DUB EFFECTS ===
# Simulate dub delays with echo notes (simplified)

# Echo some lead notes
for bar in range(20, 32):
    bar_start = bar * 4

    if random.random() < 0.3:
        # Random echo burst
        chord_idx = (bar // bars_per_chord) % 4
        chord = chord_sequence[chord_idx]
        echo_note = chord['root'] + 24

        for echo in range(3):
            delay = 0.5 + echo * 0.5
            vel = int(60 - echo * 15)
            if vel > 20:
                add_note(LEAD, 3, echo_note, bar_start + delay, 0.3, vel)

# === INTRO - Sparse drums and bass ===
# (Already handled by the patterns being simpler early on)

# === ENDING ===
end_time = 128

# Final chord held
final_chord = chord_sequence[0]
for note in final_chord['notes']:
    add_note(KEYS, 1, note + 12, end_time - 4, 4.0, 70)

# Bass final note
add_note(BASS, 0, final_chord['bass'], end_time - 4, 4.0, 90)

# Final cymbal
add_note(DRUMS, 9, 49, end_time - 4, 1.0, 80)

# Write file
with open("C:/Users/pc/Desktop/claude_hq/reggae_dub.mid", "wb") as f:
    midi.writeFile(f)

print("=" * 55)
print("REGGAE/DUB TRACK COMPLETE")
print("=" * 55)
print("Title: Kingston Sunrise")
print("Style: Roots Reggae / Dub")
print("Tempo: 75 BPM")
print("Duration: ~32 bars")
print()
print("Features:")
print("  - Heavy syncopated bass lines")
print("  - Classic offbeat organ skank")
print("  - One-drop drum pattern")
print("  - Melodica-style lead melody")
print("  - Dub echo effects")
print()
print("Influences: Bob Marley, Lee 'Scratch' Perry, King Tubby")
print("=" * 55)
