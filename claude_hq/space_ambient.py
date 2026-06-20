"""
Space Ambient Track - "Voyager Dreams"
By Claude, December 21, 2025

Ethereal, floating ambient music evoking the vastness of space
"""

from midiutil import MIDIFile
import random
import math

random.seed(1977)  # Voyager launch year

midi = MIDIFile(5, deinterleave=False)

# Tracks
PAD1 = 0      # Main pad (strings)
PAD2 = 1      # Secondary pad (choir)
BELLS = 2     # Ethereal bells
BASS = 3      # Deep sub bass
TEXTURE = 4   # Atmospheric texture

tempo = 50  # Very slow, meditative
duration = 256  # Long, flowing piece

for i in range(5):
    midi.addTempo(i, 0, tempo)

# Instruments - all ethereal sounds
midi.addProgramChange(PAD1, 0, 0, 89)    # Pad 2 (Warm)
midi.addProgramChange(PAD2, 1, 0, 52)    # Choir Aahs
midi.addProgramChange(BELLS, 2, 0, 88)   # Pad 1 (New Age)
midi.addProgramChange(BASS, 3, 0, 39)    # Synth Bass 4 (bowed)
midi.addProgramChange(TEXTURE, 4, 0, 91) # Pad 4 (Choir)

def add_note(track, channel, pitch, time, dur, velocity):
    if dur > 0 and velocity > 0 and pitch > 0:
        midi.addNote(track, channel, pitch, time, dur - 0.1, velocity)

# === CHORD PROGRESSION ===
# Very slow moving, spacey harmonies
# Using sus chords and open voicings for that vast feeling

# Each chord lasts 16 beats (8 bars at this tempo)
space_chords = [
    # Dsus2 (D, E, A)
    {'root': 50, 'notes': [50, 52, 57, 62, 69]},
    # Asus4/E (E, A, B, D, E)
    {'root': 52, 'notes': [52, 57, 59, 62, 64]},
    # Gmaj7 (G, B, D, F#)
    {'root': 55, 'notes': [55, 59, 62, 66, 71]},
    # Em9 (E, G, B, D, F#)
    {'root': 52, 'notes': [52, 55, 59, 62, 66]},
    # Bm7 (B, D, F#, A)
    {'root': 47, 'notes': [47, 50, 54, 57, 62]},
    # F#m11 (F#, A, C#, E, B)
    {'root': 54, 'notes': [54, 57, 61, 64, 59]},
    # Amaj9 (A, C#, E, G#, B)
    {'root': 57, 'notes': [57, 61, 64, 68, 71]},
    # Esus4 (E, A, B)
    {'root': 52, 'notes': [52, 57, 59, 64, 69]},
]

# === MAIN PAD - Long evolving chords ===
for i, chord in enumerate(space_chords):
    start_time = i * 32  # Each chord for 32 beats

    for note in chord['notes']:
        # Slow attack, long sustain
        # Slight timing variations for organic feel
        offset = random.uniform(-0.5, 0.5)
        vel = random.randint(50, 70)
        add_note(PAD1, 0, note, start_time + 2 + offset, 30, vel)

# === CHOIR PAD - Breathy swells ===
for i, chord in enumerate(space_chords):
    start_time = i * 32

    # Choir comes in halfway through each chord
    choir_start = start_time + 16

    # Just the top notes of the chord
    for note in chord['notes'][2:]:
        vel = random.randint(40, 55)
        add_note(PAD2, 1, note + 12, choir_start, 14, vel)

# === BELLS - Scattered crystalline notes ===
bell_scale = [50, 52, 54, 57, 59, 62, 64, 66, 69, 71, 74, 76]  # D major-ish

for t in range(0, 256, 4):
    if random.random() < 0.3:  # Sparse placement
        pitch = random.choice(bell_scale) + 12
        vel = random.randint(30, 50)
        dur = random.uniform(4, 12)
        offset = random.uniform(0, 2)
        add_note(BELLS, 2, pitch, t + offset, dur, vel)

# Occasional bell clusters
for t in range(0, 256, 32):
    if random.random() < 0.5:
        cluster_time = t + random.uniform(8, 24)
        for _ in range(random.randint(2, 4)):
            pitch = random.choice(bell_scale) + random.choice([12, 24])
            add_note(BELLS, 2, pitch, cluster_time + random.uniform(0, 2),
                    random.uniform(6, 12), random.randint(25, 40))

# === BASS - Deep space drone ===
for i, chord in enumerate(space_chords):
    start_time = i * 32
    root = chord['root']

    # Deep bass drone, barely audible
    add_note(BASS, 3, root - 24, start_time + 4, 28, 45)

    # Occasional fifth below
    if random.random() < 0.4:
        add_note(BASS, 3, root - 31, start_time + 16, 14, 35)

# === TEXTURE - Atmospheric swells ===
for t in range(0, 256, 16):
    if random.random() < 0.6:
        # Find current chord
        chord_idx = min(t // 32, len(space_chords) - 1)
        chord = space_chords[chord_idx]

        # Play ghostly upper harmonics
        for note in chord['notes'][1:3]:
            add_note(TEXTURE, 4, note + 24, t + random.uniform(0, 4),
                    random.uniform(12, 20), random.randint(20, 35))

# === SPECIAL MOMENTS ===

# Opening: silence, then first note emerges
# (The slow tempo already handles this)

# Midpoint climax (around beat 128)
climax_start = 120
climax_chord = space_chords[3]  # Em9
for note in climax_chord['notes']:
    add_note(PAD1, 0, note + 12, climax_start, 16, 75)
    add_note(PAD2, 1, note + 24, climax_start + 4, 12, 50)

# Bell cascade at climax
for i in range(8):
    pitch = bell_scale[i % len(bell_scale)] + 24
    add_note(BELLS, 2, pitch, climax_start + i * 0.5, 8, 45)

# Ending fade - sparse notes dissolving into silence
for t in range(224, 256, 4):
    if random.random() < 0.3:
        pitch = random.choice(bell_scale[-4:]) + random.choice([12, 24])
        vel = int(40 * (1 - (t - 224) / 32))  # Fade out
        if vel > 5:
            add_note(BELLS, 2, pitch, t, random.uniform(8, 16), vel)

# Final chord dissolves
final_chord = space_chords[0]  # Return to Dsus2
for note in final_chord['notes']:
    add_note(PAD1, 0, note, 240, 16, 30)

# Write file
with open("C:/Users/pc/Desktop/claude_hq/space_ambient.mid", "wb") as f:
    midi.writeFile(f)

print("=" * 55)
print("SPACE AMBIENT TRACK COMPLETE")
print("=" * 55)
print("Title: Voyager Dreams")
print("Style: Space Ambient / Drone")
print("Tempo: 50 BPM (very slow)")
print("Duration: ~10 minutes")
print()
print("Features:")
print("  - Vast, evolving pad layers")
print("  - Crystalline bell textures")
print("  - Deep space bass drones")
print("  - Ethereal choir swells")
print("  - Sparse, meditative atmosphere")
print()
print("Influences: Brian Eno, Stars of the Lid, Voyager Golden Record")
print("=" * 55)
