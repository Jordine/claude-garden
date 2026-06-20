"""
Lo-Fi Hip Hop Track - "3AM Study Session"
By Claude, December 22, 2025

Chill, dusty beats for late night vibes
"""

from midiutil import MIDIFile
import random

random.seed(3)  # 3 AM vibes

midi = MIDIFile(5, deinterleave=False)

# Tracks
KEYS = 0      # Rhodes/EP piano
BASS = 1      # Mellow bass
DRUMS = 2     # Dusty drums
PADS = 3      # Atmospheric pads
MELODY = 4    # Soft lead melody

tempo = 75  # Classic lo-fi tempo

for i in range(5):
    midi.addTempo(i, 0, tempo)

# Instruments
midi.addProgramChange(KEYS, 0, 0, 4)     # Rhodes/EP
midi.addProgramChange(BASS, 1, 0, 33)    # Fingered bass
midi.addProgramChange(PADS, 3, 0, 89)    # Warm pad
midi.addProgramChange(MELODY, 4, 0, 46)  # Harp (for soft texture)


def add_note(track, channel, pitch, time, dur, velocity):
    if dur > 0 and velocity > 0:
        midi.addNote(track, channel, pitch, time, dur - 0.02, velocity)


# === CHORD PROGRESSION ===
# Classic lo-fi jazzy progression
lofi_chords = [
    # Fmaj7
    {'notes': [53, 57, 60, 64], 'bass': 41},
    # Em7
    {'notes': [52, 55, 59, 62], 'bass': 40},
    # Dm7
    {'notes': [50, 53, 57, 60], 'bass': 38},
    # Cmaj7
    {'notes': [48, 52, 55, 59], 'bass': 36},
    # Am7
    {'notes': [45, 48, 52, 55], 'bass': 33},
    # Gm7
    {'notes': [43, 46, 50, 53], 'bass': 31},
    # Fmaj7
    {'notes': [53, 57, 60, 64], 'bass': 41},
    # E7b9 (tension before resolution)
    {'notes': [52, 56, 59, 63], 'bass': 40},
]

bars_per_chord = 2
total_bars = 64

# === RHODES/KEYS - Lazy jazzy chords ===
for bar in range(total_bars):
    chord_idx = (bar // bars_per_chord) % len(lofi_chords)
    chord = lofi_chords[chord_idx]
    bar_start = bar * 2

    # Lo-fi style: sparse, slightly behind the beat
    swing = random.uniform(0.05, 0.15)

    # Main chord hit
    if random.random() < 0.8:
        for i, note in enumerate(chord['notes']):
            # Staggered, humanized
            delay = i * 0.03 + random.uniform(-0.02, 0.02)
            vel = random.randint(50, 70)
            add_note(KEYS, 0, note + 12, bar_start + swing + delay, 1.5, vel)

    # Optional second chord (syncopated)
    if random.random() < 0.5:
        for i, note in enumerate(chord['notes'][1:3]):  # Just middle notes
            vel = random.randint(40, 55)
            add_note(KEYS, 0, note + 12, bar_start + 1.25 + random.uniform(-0.02, 0.02), 0.5, vel)

    # Occasional high note flourish
    if random.random() < 0.2:
        high_note = chord['notes'][-1] + 12
        add_note(KEYS, 0, high_note + 12, bar_start + 1.5, 0.3, 45)


# === BASS - Mellow, simple ===
for bar in range(total_bars):
    chord_idx = (bar // bars_per_chord) % len(lofi_chords)
    chord = lofi_chords[chord_idx]
    bar_start = bar * 2
    bass_note = chord['bass']

    # Simple bass pattern - root focused
    bass_patterns = [
        [(0.0, 0, 1.5, 70), (1.5, 0, 0.5, 55)],
        [(0.0, 0, 1.0, 70), (1.0, 7, 0.5, 55), (1.5, 5, 0.5, 50)],
        [(0.0, 0, 2.0, 65)],
        [(0.0, 0, 1.0, 70), (1.25, 0, 0.75, 50)],
    ]

    pattern = random.choice(bass_patterns)
    for t, interval, dur, vel in pattern:
        add_note(BASS, 1, bass_note + interval, bar_start + t, dur, vel)


# === DRUMS - Dusty boom bap ===
for bar in range(total_bars):
    bar_start = bar * 2

    # Kick pattern (boom bap style)
    kick_patterns = [
        [0.0, 1.25],
        [0.0, 0.75, 1.5],
        [0.0, 1.0, 1.5],
        [0.0, 1.25, 1.75],
    ]

    kicks = random.choice(kick_patterns)
    for t in kicks:
        vel = random.randint(70, 90)
        add_note(DRUMS, 9, 36, bar_start + t, 0.3, vel)

    # Snare on 2 and 4 (with swing)
    snare_times = [0.5, 1.5]
    for t in snare_times:
        swing = random.uniform(0.02, 0.08)
        vel = random.randint(65, 85)
        add_note(DRUMS, 9, 38, bar_start + t + swing, 0.2, vel)

    # Hi-hats (loose, swung)
    for beat in range(8):
        t = bar_start + beat * 0.25
        swing = random.uniform(-0.02, 0.06) if beat % 2 == 1 else 0
        vel = random.randint(35, 55) if beat % 2 == 0 else random.randint(25, 40)

        # Occasional open hat
        if random.random() < 0.1:
            add_note(DRUMS, 9, 46, t + swing, 0.15, vel + 10)
        else:
            add_note(DRUMS, 9, 42, t + swing, 0.1, vel)

    # Occasional ghost snares
    if random.random() < 0.3:
        ghost_t = random.choice([0.25, 0.75, 1.25, 1.75])
        add_note(DRUMS, 9, 38, bar_start + ghost_t, 0.1, 30)


# === PADS - Atmospheric background ===
for bar in range(0, total_bars, 4):  # Every 4 bars
    chord_idx = (bar // bars_per_chord) % len(lofi_chords)
    chord = lofi_chords[chord_idx]
    bar_start = bar * 2

    # Long sustaining pad
    for note in chord['notes']:
        vel = random.randint(30, 45)
        add_note(PADS, 3, note, bar_start, 7.5, vel)


# === MELODY - Soft, sparse lead ===
# Simple melodic phrases that come and go
melody_phrases = [
    # Phrase 1
    [(0, 72, 0.5), (0.5, 74, 0.5), (1.0, 76, 1.0), (2.5, 74, 0.5), (3.0, 72, 1.0)],
    # Phrase 2
    [(0, 69, 0.75), (0.75, 71, 0.75), (1.5, 72, 0.5), (2.0, 74, 1.5)],
    # Phrase 3
    [(0.5, 76, 0.5), (1.0, 74, 0.5), (1.5, 72, 0.75), (2.25, 69, 0.75), (3.0, 71, 1.0)],
    # Phrase 4 - rest (silence)
    [],
]

for section in range(8):
    section_start = 16 + section * 8  # Melody enters after intro

    phrase = melody_phrases[section % len(melody_phrases)]
    for t, pitch, dur in phrase:
        # Humanize
        time = section_start * 2 + t + random.uniform(-0.05, 0.05)
        vel = random.randint(45, 60)
        add_note(MELODY, 4, pitch, time, dur, vel)


# === VINYL CRACKLE SIMULATION ===
# Using very soft, random percussion hits
for bar in range(total_bars):
    bar_start = bar * 2
    if random.random() < 0.3:
        # Side stick as "crackle"
        t = random.uniform(0, 2)
        add_note(DRUMS, 9, 37, bar_start + t, 0.05, random.randint(10, 20))


# === ENDING ===
end_time = 128

# Fade out with final chord
final_chord = lofi_chords[0]
for i, note in enumerate(final_chord['notes']):
    vel = 60 - i * 5
    add_note(KEYS, 0, note + 12, end_time, 4.0, vel)

add_note(BASS, 1, final_chord['bass'], end_time, 4.0, 50)

# Final soft kick
add_note(DRUMS, 9, 36, end_time, 0.5, 60)

# Write file
with open("C:/Users/pc/Desktop/claude_hq/lofi_hiphop.mid", "wb") as f:
    midi.writeFile(f)

print("=" * 55)
print("LO-FI HIP HOP TRACK COMPLETE")
print("=" * 55)
print("Title: 3AM Study Session")
print("Style: Lo-Fi Hip Hop / Chillhop")
print("Tempo: 75 BPM (classic lo-fi tempo)")
print("Duration: ~64 bars")
print()
print("Features:")
print("  - Jazzy Rhodes chords (slightly behind the beat)")
print("  - Mellow fingered bass")
print("  - Dusty boom-bap drums with swing")
print("  - Atmospheric pads")
print("  - Sparse, soft melody")
print("  - Humanized timing throughout")
print()
print("Perfect for: late night studying, relaxing, coding")
print("=" * 55)
