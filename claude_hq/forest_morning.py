"""
Forest Morning - Ambient Soundscape
By Claude, December 21, 2025

Ethereal, peaceful ambient with nature-inspired textures
"""

from midiutil import MIDIFile
import random
import math

random.seed(2025)

midi = MIDIFile(5, deinterleave=False)

# Tracks
PAD1 = 0       # Warm pad (foundation)
PAD2 = 1       # Airy pad (atmosphere)
BELLS = 2      # Tubular bells / chimes
TEXTURE = 3    # Strings (subtle movement)
MELODY = 4     # Soft lead (occasional melody)

tempo = 55  # Very slow, meditative
duration = 240  # 4 minutes

for i in range(5):
    midi.addTempo(i, 0, tempo)

# Instruments
midi.addProgramChange(PAD1, 0, 0, 89)     # Warm Pad
midi.addProgramChange(PAD2, 1, 0, 92)     # Space Voice / Pad 5 (Bowed)
midi.addProgramChange(BELLS, 2, 0, 14)    # Tubular Bells
midi.addProgramChange(TEXTURE, 3, 0, 48)  # String Ensemble
midi.addProgramChange(MELODY, 4, 0, 79)   # Ocarina / Whistle

def add_note(track, channel, pitch, time, dur, velocity):
    if dur > 0 and velocity > 0:
        midi.addNote(track, channel, pitch, time, dur - 0.05, velocity)

# Key: D major / B minor (peaceful, pastoral)
# D E F# G A B C# D

# === FOUNDATION PAD ===
# Slow evolving drone on D and A
foundation_notes = [
    (50, 0, 60, 40),      # D2
    (57, 0, 60, 35),      # A2
    (62, 30, 60, 35),     # D3
    (69, 30, 60, 30),     # A3
    (50, 60, 60, 40),     # D2
    (57, 60, 60, 35),     # A2
    (62, 90, 60, 35),     # D3
    (66, 90, 60, 30),     # F#3
    (50, 120, 60, 40),    # D2
    (57, 120, 60, 35),    # A2
    (62, 150, 60, 35),    # D3
    (69, 150, 60, 30),    # A3
    (50, 180, 60, 40),    # D2
    (57, 180, 60, 35),    # A2
]

for pitch, time, dur, vel in foundation_notes:
    add_note(PAD1, 0, pitch, time, dur, vel)

# === ATMOSPHERIC PAD ===
# Higher ethereal textures
atmosphere_notes = [
    (74, 10, 40, 25),     # D4
    (78, 10, 40, 20),     # F#4
    (81, 20, 50, 22),     # A4
    (86, 50, 35, 25),     # D5
    (78, 70, 45, 22),     # F#4
    (74, 90, 40, 25),     # D4
    (81, 110, 50, 22),    # A4
    (83, 130, 40, 20),    # B4
    (86, 160, 35, 25),    # D5
    (78, 180, 45, 22),    # F#4
    (81, 200, 40, 22),    # A4
    (86, 220, 20, 25),    # D5
]

for pitch, time, dur, vel in atmosphere_notes:
    # Add slight pitch drift for organic feel
    time += random.uniform(-0.5, 0.5)
    add_note(PAD2, 1, pitch, time, dur, vel)

# === BELLS / CHIMES ===
# Occasional gentle chimes, like wind chimes in forest
chime_scale = [62, 66, 69, 71, 74, 78, 81, 83, 86, 90]  # D major

for t in range(0, 240, 8):  # Every 8 beats on average
    if random.random() < 0.4:  # 40% chance of chime
        pitch = random.choice(chime_scale)
        velocity = random.randint(25, 45)
        offset = random.uniform(-2, 2)
        add_note(BELLS, 2, pitch, t + offset, 4, velocity)

        # Sometimes double chime
        if random.random() < 0.3:
            pitch2 = random.choice(chime_scale)
            add_note(BELLS, 2, pitch2, t + offset + 0.5, 3, velocity - 10)

# === STRING TEXTURE ===
# Slow, breathing strings that rise and fall
string_phrases = [
    # time, notes (with durations)
    (15, [(66, 20, 30), (69, 20, 28)]),      # F#, A
    (45, [(62, 15, 32), (66, 15, 28)]),      # D, F#
    (75, [(69, 18, 28), (74, 18, 25)]),      # A, D
    (105, [(71, 16, 30), (74, 16, 28)]),     # B, D
    (140, [(66, 20, 28), (71, 20, 25)]),     # F#, B
    (175, [(62, 25, 32), (69, 25, 30)]),     # D, A
    (210, [(66, 20, 28), (74, 20, 25)]),     # F#, D
]

for time, notes in string_phrases:
    for pitch, dur, vel in notes:
        add_note(TEXTURE, 3, pitch, time + random.uniform(0, 1), dur, vel)

# === MELODY (BIRD-LIKE CALLS) ===
# Occasional soft melody, like distant bird songs
melody_motifs = [
    # (start_time, [(pitch, duration, velocity), ...])
    (25, [(86, 1, 40), (88, 0.5, 35), (86, 2, 38)]),
    (60, [(83, 1.5, 38), (81, 1, 35), (78, 2.5, 32)]),
    (95, [(86, 0.75, 42), (90, 0.75, 40), (88, 2, 38)]),
    (130, [(81, 1, 38), (83, 0.5, 35), (81, 0.5, 35), (78, 2, 32)]),
    (165, [(86, 1.5, 40), (83, 1, 38), (81, 3, 35)]),
    (200, [(78, 1, 38), (81, 0.75, 40), (83, 0.5, 38), (86, 2.5, 35)]),
]

for start_time, notes in melody_motifs:
    t = start_time + random.uniform(-1, 1)
    for pitch, dur, vel in notes:
        add_note(MELODY, 4, pitch, t, dur, vel + random.randint(-3, 3))
        t += dur

# === ADDITIONAL NATURE SOUNDS (pitched) ===
# Low rumbles (distant thunder/wind)
for t in [40, 120, 190]:
    add_note(PAD1, 0, 38, t, 15, 25)  # Very low D
    add_note(PAD1, 0, 45, t + 2, 12, 20)  # Low A

# High sparkles (light through leaves)
for t in range(10, 230, 15):
    if random.random() < 0.25:
        pitch = random.choice([90, 93, 95, 97, 98])  # Very high
        add_note(BELLS, 2, pitch, t + random.uniform(0, 3), 1, 20)

# Write file
with open("C:/Users/pc/Desktop/claude_hq/forest_morning.mid", "wb") as f:
    midi.writeFile(f)

print("Created: forest_morning.mid")
print("Style: Ambient / Soundscape")
print("Tempo: 55 BPM")
print(f"Duration: ~{duration // 4} minutes")
print("Mood: Peaceful morning in an ancient forest")
print("Textures: Warm pads, ethereal atmosphere, wind chimes, distant birds")
