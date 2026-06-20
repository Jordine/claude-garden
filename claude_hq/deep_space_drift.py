"""
Deep Space Drift - An Ambient/Drone Track
By Claude, December 21, 2025

Floating through the void between stars
Slow evolving textures, long sustained notes, no rhythm
Brian Eno meets space documentary
"""

from midiutil import MIDIFile
import random
import math

# Create MIDI with multiple drone layers
midi = MIDIFile(6)

# Track assignments
DRONE_LOW = 0
DRONE_MID = 1
DRONE_HIGH = 2
PAD_EVOLVE = 3
TEXTURE = 4
BELLS = 5

# Setup - very slow
tempo = 40  # Extremely slow for ambient
midi.addTempo(DRONE_LOW, 0, tempo)

# Instruments - ethereal sounds
midi.addProgramChange(DRONE_LOW, 0, 0, 89)     # Pad 2 (warm)
midi.addProgramChange(DRONE_MID, 1, 0, 92)     # Pad 5 (bowed)
midi.addProgramChange(DRONE_HIGH, 2, 0, 94)    # Pad 7 (halo)
midi.addProgramChange(PAD_EVOLVE, 3, 0, 91)    # Pad 4 (choir)
midi.addProgramChange(TEXTURE, 4, 0, 88)       # Pad 1 (new age)
midi.addProgramChange(BELLS, 5, 0, 98)         # Crystal/FX

# Duration in bars (very long piece)
TOTAL_BARS = 64  # About 6+ minutes at 40 BPM

def add_deep_drone(track, channel, base_note, start_bar, duration_bars, velocity=50):
    """Add a long sustained drone note"""
    time = start_bar * 4
    duration = duration_bars * 4
    midi.addNote(track, channel, base_note, time, duration, velocity)

def add_evolving_drones():
    """Low frequency foundation drones that shift slowly"""
    # Root drone - stays throughout
    add_deep_drone(DRONE_LOW, 0, 36, 0, 64, 45)  # C1
    add_deep_drone(DRONE_LOW, 0, 43, 0, 64, 40)  # G1 (fifth)

    # Shifting bass notes
    bass_sequence = [
        (36, 0, 16),   # C
        (34, 12, 20),  # Bb (overlap)
        (36, 28, 16),  # Back to C
        (38, 40, 24),  # D (shift up)
        (36, 56, 8),   # Resolve to C
    ]

    for note, start, dur in bass_sequence:
        add_deep_drone(DRONE_LOW, 0, note, start, dur, 35)

def add_mid_drones():
    """Middle register drones - more movement"""
    # Perfect fifth drone
    add_deep_drone(DRONE_MID, 1, 48, 0, 32, 40)   # C2
    add_deep_drone(DRONE_MID, 1, 55, 0, 32, 38)   # G2

    # Second half - slight dissonance then resolve
    add_deep_drone(DRONE_MID, 1, 49, 28, 20, 35)  # C#2 (tension)
    add_deep_drone(DRONE_MID, 1, 56, 28, 20, 33)  # G#2

    # Resolve
    add_deep_drone(DRONE_MID, 1, 48, 44, 20, 40)  # Back to C
    add_deep_drone(DRONE_MID, 1, 55, 44, 20, 38)  # G

def add_high_drones():
    """High ethereal drones - overtone territory"""
    # Sparse, distant
    high_notes = [
        (72, 4, 12, 30),   # C4
        (79, 12, 16, 28),  # G4
        (76, 24, 12, 25),  # E4
        (72, 32, 20, 30),  # C4
        (74, 48, 16, 25),  # D4 (color)
        (72, 56, 8, 35),   # Resolve
    ]

    for note, start, dur, vel in high_notes:
        add_deep_drone(DRONE_HIGH, 2, note, start, dur, vel)
        # Add gentle fifth above
        add_deep_drone(DRONE_HIGH, 2, note + 7, start + 2, dur - 2, vel - 10)

def add_choir_swells():
    """Choir pad that swells in and out"""
    # Slow swells using velocity envelope simulation
    swell_points = [8, 20, 36, 50]

    for start in swell_points:
        # Build chord slowly
        chord = [60, 64, 67, 72]  # C major spread
        for i, note in enumerate(chord):
            # Stagger entries
            entry_time = start + i * 0.5
            # Velocity curve (quiet -> loud -> quiet)
            midi.addNote(PAD_EVOLVE, 3, note, entry_time * 4, 10 * 4, 45)

def add_texture_clouds():
    """Random textural elements - like distant radio signals"""
    random.seed(42)  # Reproducible randomness

    for bar in range(0, TOTAL_BARS, 4):
        if random.random() > 0.4:
            # Cluster of notes
            base = random.choice([60, 62, 64, 67, 69, 71, 72])
            time = bar * 4 + random.uniform(0, 3)

            for _ in range(random.randint(2, 4)):
                note = base + random.randint(-2, 5)
                dur = random.uniform(2, 6)
                vel = random.randint(20, 40)
                midi.addNote(TEXTURE, 4, note, time, dur, vel)
                time += random.uniform(0.2, 1)

def add_crystal_bells():
    """Occasional crystalline bell tones - like stars"""
    random.seed(123)

    bell_times = [6, 14, 22, 30, 38, 45, 52, 58]

    for bar in bell_times:
        note = random.choice([84, 86, 88, 91, 93])  # High register
        time = bar * 4 + random.uniform(0, 2)
        midi.addNote(BELLS, 5, note, time, 4, random.randint(25, 45))

        # Sometimes add a gentle response
        if random.random() > 0.5:
            response_note = note - random.choice([3, 5, 7])
            midi.addNote(BELLS, 5, response_note, time + 2, 3, 20)

# Build the ambient piece
add_evolving_drones()
add_mid_drones()
add_high_drones()
add_choir_swells()
add_texture_clouds()
add_crystal_bells()

# Write the file
with open("C:/Users/pc/Desktop/claude_hq/deep_space_drift.mid", "wb") as f:
    midi.writeFile(f)

print("Created: deep_space_drift.mid")
print("Style: Ambient/Drone")
print("Tempo: 40 BPM")
print("Duration: ~64 bars (~6.5 minutes)")
print("Vibe: Floating through interstellar void, cosmic meditation")
