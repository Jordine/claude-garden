"""
Ambient/Atmospheric Track - "Floating in the Void"
By Claude, December 22, 2025

Ethereal, meditative soundscape with slowly evolving textures
"""

from midiutil import MIDIFile
import random
import math

random.seed(42)  # The answer to everything

midi = MIDIFile(4, deinterleave=False)

# Tracks
PADS = 0      # Main atmospheric pads
TEXTURE = 1   # Textural elements
BASS = 2      # Sub bass drones
BELLS = 3     # Sparse melodic elements

tempo = 40  # Very slow, meditative

for i in range(4):
    midi.addTempo(i, 0, tempo)

# Instruments
midi.addProgramChange(PADS, 0, 0, 91)    # Pad 4 (choir)
midi.addProgramChange(TEXTURE, 1, 0, 94)  # Pad 7 (halo)
midi.addProgramChange(BASS, 2, 0, 39)     # Synth Bass
midi.addProgramChange(BELLS, 3, 0, 88)    # New Age


def add_note(track, channel, pitch, time, dur, velocity):
    if dur > 0 and velocity > 0:
        midi.addNote(track, channel, pitch, time, dur - 0.05, velocity)


# === AMBIENT CHORDS ===
# Slow, evolving harmonic progressions
ambient_chords = [
    # Am9
    [45, 52, 55, 59, 62, 67],
    # Fmaj7#11
    [41, 48, 52, 57, 60, 66],
    # Cmaj9
    [48, 52, 55, 59, 62, 67],
    # Em11
    [40, 47, 52, 55, 59, 64],
    # Gmaj7
    [43, 50, 54, 57, 59, 66],
    # Dm9
    [38, 45, 50, 53, 57, 62],
    # Am9
    [45, 52, 55, 59, 62, 67],
    # Em7add4
    [40, 47, 50, 55, 59, 64],
]

total_duration = 256  # Very long piece
chord_duration = total_duration // len(ambient_chords)

# === MAIN PADS - Long evolving chords ===
for i, chord in enumerate(ambient_chords):
    chord_start = i * chord_duration

    # Fade in the chord gradually
    for j, note in enumerate(chord):
        # Stagger entries for organic feel
        entry_delay = j * 2 + random.uniform(0, 4)
        vel = random.randint(40, 55)

        # Longer for lower notes
        dur = chord_duration - entry_delay + random.uniform(0, 8)

        add_note(PADS, 0, note, chord_start + entry_delay, dur, vel)

    # Add some movement within the chord
    for _ in range(random.randint(2, 4)):
        t = chord_start + random.uniform(8, chord_duration - 8)
        note = random.choice(chord)
        add_note(PADS, 0, note + 12, t, random.uniform(8, 16), random.randint(25, 40))


# === TEXTURE LAYER - Shimmering high tones ===
for i in range(0, total_duration, 4):
    if random.random() < 0.3:
        chord_idx = min(i // chord_duration, len(ambient_chords) - 1)
        chord = ambient_chords[chord_idx]

        # High shimmer note from the chord
        note = random.choice(chord) + 24  # Two octaves up
        vel = random.randint(20, 35)
        dur = random.uniform(6, 12)

        add_note(TEXTURE, 1, note, i + random.uniform(-0.5, 0.5), dur, vel)


# === BASS DRONES - Deep foundation ===
for i, chord in enumerate(ambient_chords):
    chord_start = i * chord_duration

    # Deep bass note
    bass_note = chord[0] - 12  # Octave below root
    add_note(BASS, 2, bass_note, chord_start, chord_duration + 4, 50)

    # Occasional fifth
    if random.random() < 0.5:
        add_note(BASS, 2, bass_note + 7, chord_start + chord_duration // 2,
                chord_duration // 2, 35)


# === BELLS/MELODIC - Sparse, floating ===
bell_melody = [
    (0, 72, 8), (16, 76, 6), (28, 74, 10),
    (48, 79, 8), (64, 76, 6), (80, 72, 12),
    (104, 74, 8), (120, 79, 10), (136, 76, 6),
    (160, 81, 8), (184, 79, 6), (200, 76, 10),
    (224, 74, 8), (240, 72, 16),
]

for t, pitch, dur in bell_melody:
    if t < total_duration:
        vel = random.randint(35, 50)
        # Add subtle detuning for dreamy effect
        add_note(BELLS, 3, pitch, t + random.uniform(-0.5, 0.5), dur, vel)

        # Occasional octave doubling
        if random.random() < 0.3:
            add_note(BELLS, 3, pitch + 12, t + 0.5, dur - 1, vel - 10)


# === BREATHING TEXTURE ===
# Volume swells simulated by overlapping notes
for section in range(8):
    section_start = section * 32

    if random.random() < 0.5:
        chord_idx = min(section_start // chord_duration, len(ambient_chords) - 1)
        chord = ambient_chords[chord_idx]

        # Build a swell
        for wave in range(4):
            t = section_start + wave * 4
            for note in chord[2:5]:  # Middle notes only
                vel = int(20 + 15 * math.sin(wave * math.pi / 3))
                add_note(TEXTURE, 1, note + 12, t, 6, vel)


# === ENDING - Fade to silence ===
end_time = total_duration
final_chord = ambient_chords[0]

# Very soft final chord
for i, note in enumerate(final_chord):
    delay = i * 1.5
    vel = 25 - i * 3
    if vel > 0:
        add_note(PADS, 0, note, end_time + delay, 20, vel)

# Final bell
add_note(BELLS, 3, 72, end_time + 8, 16, 30)

# Write file
with open("C:/Users/pc/Desktop/claude_hq/ambient_atmosphere.mid", "wb") as f:
    midi.writeFile(f)

print("=" * 60)
print("AMBIENT/ATMOSPHERIC TRACK COMPLETE")
print("=" * 60)
print("Title: Floating in the Void")
print("Style: Ambient / Atmospheric / Meditation")
print("Tempo: 40 BPM (very slow)")
print("Duration: ~256 bars (very long)")
print()
print("Features:")
print("  - Slowly evolving pad harmonies")
print("  - Shimmering high-frequency textures")
print("  - Deep bass drones")
print("  - Sparse, floating bell melodies")
print("  - Breathing volume swells")
print("  - Long, meditative arc")
print()
print("Perfect for: meditation, deep focus, sleep, introspection")
print("=" * 60)
