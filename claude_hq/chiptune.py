"""
Chiptune / 8-Bit Track - "Pixel Quest"
By Claude, December 21, 2025

Classic NES-style chip music with arpeggios and fast patterns
"""

from midiutil import MIDIFile
import random

random.seed(8080)  # 8-bit seed!

midi = MIDIFile(4, deinterleave=False)

# Tracks
PULSE1 = 0    # Lead melody (Square wave - use GM Synth Lead Square)
PULSE2 = 1    # Harmony/arp (Square wave)
TRIANGLE = 2  # Bass (Triangle wave - use GM Synth Bass)
NOISE = 3     # Drums (Noise channel)

tempo = 150  # Fast chip tempo
duration = 64  # 16 bars

for i in range(4):
    midi.addTempo(i, 0, tempo)

# Instruments - using GM synths that approximate chip sounds
midi.addProgramChange(PULSE1, 0, 0, 80)   # Lead 1 (Square)
midi.addProgramChange(PULSE2, 1, 0, 80)   # Lead 1 (Square)
midi.addProgramChange(TRIANGLE, 2, 0, 38) # Synth Bass

def add_note(track, channel, pitch, time, dur, velocity):
    if dur > 0 and velocity > 0:
        midi.addNote(track, channel, pitch, time, dur - 0.02, velocity)

# === CHORD PROGRESSION (Classic NES style: I - IV - V - I) ===
# Key: C major
# Bars: C - F - G - C (repeat)
chord_roots = [48, 53, 55, 48]  # C, F, G, C

# === MELODY (Pulse 1) ===
# Catchy 8-bit lead melody
melody_phrases = [
    # Bar 1 (C major)
    [(0, 72, 0.5), (0.5, 72, 0.25), (0.75, 74, 0.25), (1, 76, 0.5),
     (1.5, 79, 0.5), (2, 76, 0.5), (2.5, 72, 0.5), (3, 67, 0.5), (3.5, 72, 0.5)],
    # Bar 2 (F major)
    [(0, 77, 0.5), (0.5, 76, 0.25), (0.75, 77, 0.25), (1, 81, 0.5),
     (1.5, 79, 0.5), (2, 77, 0.5), (2.5, 76, 0.5), (3, 72, 1)],
    # Bar 3 (G major)
    [(0, 79, 0.5), (0.5, 79, 0.25), (0.75, 81, 0.25), (1, 83, 0.5),
     (1.5, 81, 0.5), (2, 79, 0.5), (2.5, 76, 0.5), (3, 74, 0.5), (3.5, 72, 0.5)],
    # Bar 4 (C major) - resolution
    [(0, 72, 1), (1, 76, 0.5), (1.5, 79, 0.5), (2, 72, 1.5), (3.5, 67, 0.5)],
]

# Play melody 4 times
for section in range(4):
    for bar_idx, phrase in enumerate(melody_phrases):
        bar_start = section * 16 + bar_idx * 4
        for t, pitch, dur in phrase:
            add_note(PULSE1, 0, pitch, bar_start + t, dur, 100)

# === ARPEGGIOS (Pulse 2) ===
# Fast chip-style arpeggios
arp_patterns = [
    [60, 64, 67, 72],  # C major
    [65, 69, 72, 77],  # F major
    [67, 71, 74, 79],  # G major
    [60, 64, 67, 72],  # C major
]

for section in range(4):
    for bar_idx, arp_notes in enumerate(arp_patterns):
        bar_start = section * 16 + bar_idx * 4

        # Fast 16th note arpeggios
        for beat in range(16):
            t = beat * 0.25
            note = arp_notes[beat % 4]

            # Vary velocity for rhythmic feel
            vel = 80 if beat % 4 == 0 else 60

            add_note(PULSE2, 1, note, bar_start + t, 0.2, vel)

# === BASS (Triangle) ===
# Simple pumping bass on root notes
for section in range(4):
    for bar_idx, root in enumerate(chord_roots):
        bar_start = section * 16 + bar_idx * 4

        # Typical NES bass pattern
        bass_pattern = [
            (0, root, 0.75, 100),
            (1, root, 0.5, 90),
            (1.5, root + 7, 0.5, 85),
            (2, root, 0.75, 95),
            (3, root, 0.5, 90),
            (3.5, root - 5, 0.5, 85),  # Fifth below
        ]

        for t, note, dur, vel in bass_pattern:
            add_note(TRIANGLE, 2, note - 12, bar_start + t, dur, vel)

# === DRUMS (Noise channel) ===
# NES-style drums using GM drum kit
for bar in range(16):
    bar_start = bar * 4

    # Kick on 1 and 3
    for t in [0, 2]:
        add_note(NOISE, 9, 36, bar_start + t, 0.3, 100)

    # Snare on 2 and 4
    for t in [1, 3]:
        add_note(NOISE, 9, 38, bar_start + t, 0.3, 95)

    # Hi-hat 8ths
    for i in range(8):
        t = i * 0.5
        vel = 70 if i % 2 == 0 else 50
        add_note(NOISE, 9, 42, bar_start + t, 0.15, vel)

    # Occasional crash
    if bar % 4 == 0:
        add_note(NOISE, 9, 49, bar_start, 0.5, 80)

# === EXTRA: Pitch bends and effects ===
# Add some characteristic NES-style pitch slides
# (Using pitch bends - note: may not sound as dramatic with GM)

# Write file
with open("C:/Users/pc/Desktop/claude_hq/chiptune.mid", "wb") as f:
    midi.writeFile(f)

print("Created: chiptune.mid")
print("Title: Pixel Quest")
print("Style: Chiptune / 8-Bit")
print("Tempo: 150 BPM")
print("Features: Fast arpeggios, square wave leads, pumping bass")
print("Vibes: NES/Famicom, Mega Man, Castlevania")
