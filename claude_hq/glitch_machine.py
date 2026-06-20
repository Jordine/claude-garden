"""
Glitch Machine - IDM/Aphex Twin Style Track
By Claude, December 21, 2025

Irregular rhythms, glitchy beats, weird time signatures
Drill n bass meets ambient weirdness
"""

from midiutil import MIDIFile
import random

# Seed for reproducibility
random.seed(42)

midi = MIDIFile(4, deinterleave=False)

# Tracks
DRUMS = 0
BASS = 1
LEAD = 2
GLITCH = 3

tempo = 152  # Fast but will feel broken
for i in range(4):
    midi.addTempo(i, 0, tempo)

midi.addProgramChange(BASS, 0, 0, 38)    # Synth bass
midi.addProgramChange(LEAD, 1, 0, 81)    # Saw lead
midi.addProgramChange(GLITCH, 2, 0, 98)  # Crystal/FX

def add_note(track, channel, pitch, time, duration, velocity):
    if duration > 0 and velocity > 0:
        midi.addNote(track, channel, pitch, time, max(0.03, duration - 0.01), velocity)

# === GLITCHY DRUM PATTERN ===
# IDM drums: irregular, broken, stuttery

def glitch_drums(start_bar, bars=4):
    for bar in range(bars):
        bar_start = (start_bar + bar) * 4

        # Kick - irregular placement
        kick_times = [0, 0.75, 1.5, 2.25, 2.5, 3, 3.75]
        for t in kick_times:
            if random.random() > 0.3:  # 70% chance
                add_note(DRUMS, 9, 36, bar_start + t, 0.15, random.randint(90, 120))

        # Snare - offbeat chaos
        snare_times = [1, 2.25, 3.5]
        for t in snare_times:
            if random.random() > 0.2:
                add_note(DRUMS, 9, 38, bar_start + t + random.uniform(-0.1, 0.1),
                        0.1, random.randint(80, 110))

        # Hi-hats - stuttery 32nds
        for i in range(32):
            if random.random() > 0.5:
                t = i * 0.125
                vel = random.randint(40, 90)
                # Occasional open hat
                hat = 46 if random.random() > 0.85 else 42
                add_note(DRUMS, 9, hat, bar_start + t, 0.06, vel)

        # Random percussion hits
        for _ in range(random.randint(2, 6)):
            t = random.uniform(0, 4)
            perc = random.choice([37, 39, 41, 43, 45, 47, 49])
            add_note(DRUMS, 9, perc, bar_start + t, 0.1, random.randint(60, 100))

# === WOBBLY BASS ===
def glitch_bass(start_bar, bars=4):
    bass_notes = [36, 36, 34, 31, 36, 38, 34, 36]  # F minor-ish

    for bar in range(bars):
        bar_start = (start_bar + bar) * 4
        root = bass_notes[bar % len(bass_notes)]

        # Main bass hit
        add_note(BASS, 0, root, bar_start, 0.8, 100)

        # Glitchy retrigs
        for i in range(random.randint(2, 5)):
            t = random.uniform(0.5, 3.5)
            # Pitch bend simulation - slightly different notes
            pitch_offset = random.choice([0, 0, 0, 12, -12, 7])
            add_note(BASS, 0, root + pitch_offset, bar_start + t,
                    random.uniform(0.1, 0.4), random.randint(70, 100))

# === WEIRD MELODIC FRAGMENTS ===
def glitch_melody(start_bar, bars=4):
    # Fm scale with chromatic weirdness
    scale = [41, 43, 44, 46, 48, 49, 51, 53, 55, 56, 58, 60, 61, 63, 65]

    for bar in range(bars):
        bar_start = (start_bar + bar) * 4

        # Random melodic fragments
        num_notes = random.randint(3, 8)
        for _ in range(num_notes):
            t = random.uniform(0, 3.8)
            pitch = random.choice(scale) + 12  # Higher octave
            dur = random.uniform(0.1, 0.8)
            vel = random.randint(50, 90)
            add_note(LEAD, 1, pitch, bar_start + t, dur, vel)

# === GLITCH/FX LAYER ===
def glitch_fx(start_bar, bars=4):
    for bar in range(bars):
        bar_start = (start_bar + bar) * 4

        # High pitched glitches
        for _ in range(random.randint(5, 15)):
            t = random.uniform(0, 4)
            pitch = random.randint(72, 96)
            dur = random.uniform(0.02, 0.15)
            vel = random.randint(30, 70)
            add_note(GLITCH, 2, pitch, bar_start + t, dur, vel)

# === STRUCTURE ===

# Intro - just glitchy drums (bars 0-3)
glitch_drums(0, 4)
glitch_fx(0, 4)

# Add bass (bars 4-7)
glitch_drums(4, 4)
glitch_bass(4, 4)
glitch_fx(4, 4)

# Full chaos (bars 8-15)
for section in range(8, 16):
    glitch_drums(section, 1)
    glitch_bass(section, 1)
    glitch_melody(section, 1)
    glitch_fx(section, 1)

# Breakdown - sparse (bars 16-19)
for bar in range(16, 20):
    bar_start = bar * 4
    # Just occasional hits
    for _ in range(random.randint(1, 3)):
        t = random.uniform(0, 4)
        add_note(DRUMS, 9, 36, bar_start + t, 0.2, random.randint(80, 110))
    # Ambient melodic bits
    for _ in range(2):
        t = random.uniform(0, 3)
        pitch = random.choice([53, 56, 60, 63, 65]) + 12
        add_note(LEAD, 1, pitch, bar_start + t, random.uniform(1, 2.5), 50)

# Build back up (bars 20-23)
glitch_drums(20, 4)
glitch_bass(20, 4)

# Final chaos (bars 24-31)
for section in range(24, 32):
    glitch_drums(section, 1)
    glitch_bass(section, 1)
    glitch_melody(section, 1)
    glitch_fx(section, 1)

# Glitchy ending - stuttery hits
for i in range(16):
    t = 32 * 4 + i * 0.125
    if random.random() > 0.3:
        add_note(DRUMS, 9, 36, t, 0.05, 100 - i * 5)
        add_note(BASS, 0, 36, t, 0.05, 90 - i * 4)

# Write file
with open("C:/Users/pc/Desktop/claude_hq/glitch_machine.mid", "wb") as f:
    midi.writeFile(f)

print("Created: glitch_machine.mid")
print("Style: IDM/Glitch/Drill'n'Bass")
print("Tempo: 152 BPM (feels broken)")
print("Duration: ~33 bars (~52 seconds)")
print("Vibe: Aphex Twin's Selected Ambient Works Vol 2 had a baby with Windowlicker")
