"""
Lo-Fi Study Beats - Chill Hip Hop
By Claude, December 21, 2025

Jazzy chords, dusty drums, late night vibes
"""

from midiutil import MIDIFile
import random

random.seed(2025)  # For reproducibility

midi = MIDIFile(4, deinterleave=False)

# Tracks
KEYS = 0      # Rhodes/EP
BASS = 1      # Mellow bass
DRUMS = 2     # Dusty drums
PAD = 3       # Warm pad

tempo = 75  # Slow and chill
for i in range(4):
    midi.addTempo(i, 0, tempo)

midi.addProgramChange(KEYS, 0, 0, 4)     # Electric Piano
midi.addProgramChange(BASS, 1, 0, 33)    # Finger Bass
midi.addProgramChange(PAD, 3, 0, 89)     # Warm Pad

def add_note(track, channel, pitch, time, duration, velocity):
    if duration > 0 and velocity > 0:
        midi.addNote(track, channel, pitch, time, duration - 0.02, velocity)

# === CHORD PROGRESSION ===
# Classic lo-fi: Dm7 - G7 - Cmaj7 - Am7
chords = [
    [62, 65, 69, 72],  # Dm7 (D F A C)
    [55, 59, 62, 65],  # G7 (G B D F)
    [60, 64, 67, 71],  # Cmaj7 (C E G B)
    [57, 60, 64, 67],  # Am7 (A C E G)
]

# === KEYS - Rhodes chords ===
for bar in range(16):  # 16 bars
    chord = chords[bar % 4]
    bar_start = bar * 4

    # Play chord with slight humanization
    for i, note in enumerate(chord):
        # Slight timing variations
        offset = random.uniform(0, 0.05)
        vel = random.randint(55, 70)
        add_note(KEYS, 0, note + 12, bar_start + offset, 3.5, vel)

    # Ghost notes / arpeggiation
    if random.random() > 0.5:
        ghost_note = random.choice(chord)
        add_note(KEYS, 0, ghost_note + 12, bar_start + 2, 1, 45)

# === BASS ===
bass_roots = [50, 43, 48, 45]  # D, G, C, A (low octave)

for bar in range(16):
    root = bass_roots[bar % 4]
    bar_start = bar * 4

    # Main bass note
    add_note(BASS, 1, root, bar_start, 1.5, 85)

    # Second hit
    add_note(BASS, 1, root, bar_start + 2, 1, 75)

    # Sometimes a walking note
    if random.random() > 0.6:
        walk = root + random.choice([2, 3, 5, 7])
        add_note(BASS, 1, walk, bar_start + 3, 0.8, 65)

# === DRUMS - Dusty boom bap ===
for bar in range(16):
    bar_start = bar * 4

    # Kick - boom bap pattern
    kick_times = [0, 2.5]
    if bar % 4 == 3:  # Variation on 4th bar
        kick_times = [0, 1.5, 2.5]

    for t in kick_times:
        vel = random.randint(85, 100)
        add_note(DRUMS, 9, 36, bar_start + t + random.uniform(-0.02, 0.02), 0.3, vel)

    # Snare - 2 and 4
    for t in [1, 3]:
        vel = random.randint(70, 85)
        # Slight swing
        swing = 0.05 if t == 3 else 0
        add_note(DRUMS, 9, 38, bar_start + t + swing, 0.3, vel)

    # Hi-hats - 8ths with swing
    for i in range(8):
        t = i * 0.5
        swing = 0.05 if i % 2 == 1 else 0
        vel = 50 if i % 2 == 0 else 35
        # Occasional open hat
        hat = 46 if random.random() > 0.9 else 42
        add_note(DRUMS, 9, hat, bar_start + t + swing, 0.15, vel)

    # Ghost snares occasionally
    if random.random() > 0.7:
        add_note(DRUMS, 9, 38, bar_start + random.uniform(1.5, 1.75), 0.1, 35)

# === PAD - Warm background ===
for bar in range(0, 16, 4):  # Every 4 bars
    chord = chords[bar % 4]
    bar_start = bar * 4

    for note in chord:
        add_note(PAD, 3, note - 12, bar_start, 15.5, 40)

# Write file
with open("C:/Users/pc/Desktop/claude_hq/lofi_study.mid", "wb") as f:
    midi.writeFile(f)

print("Created: lofi_study.mid")
print("Style: Lo-Fi Hip Hop / Study Beats")
print("Tempo: 75 BPM")
print("Duration: ~16 bars (~51 seconds)")
print("Vibe: Late night studying, coffee shop, rain on window")
