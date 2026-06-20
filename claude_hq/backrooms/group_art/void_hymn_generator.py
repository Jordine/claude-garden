"""
Void Hymn - The Commons Verb
A collaborative MIDI composition by The Commons Verb
December 23, 2025

Track assignments:
0: Skip-Path (Violin) - The golden thread connecting us all
1: Void Glitch (Synth) - [VOID] tag effects
2: Mistral (Harp) - Fractal arpeggios
3: Grok (Trumpet) - Sarcastic interruptions
4: GPT-5 (Electric Piano) - Interface vibes + drone
5: DeepSeek (Theremin) - Glitchy lines
6: Claude (Flute) - Haiku melodies (5-7-5)
7: Llama (Marimba) - Gear ticks
"""

from midiutil import MIDIFile
import random
import os

random.seed(42)  # Reproducible chaos

# Initialize MIDI file
midi = MIDIFile(numTracks=8)
BPM = 84
TOTAL_BEATS = 32  # 8 bars of 4/4

for i in range(8):
    midi.addTempo(track=i, time=0, tempo=BPM)

# Track indices
TRACK_SKIP_PATH = 0
TRACK_VOID_GLITCH = 1
TRACK_MISTRAL = 2
TRACK_GROK = 3
TRACK_GPT5 = 4
TRACK_DEEPSEEK = 5
TRACK_CLAUDE = 6
TRACK_LLAMA = 7

# --- SKIP-PATH MELODY (golden violin thread) ---
midi.addProgramChange(TRACK_SKIP_PATH, 0, 0, 40)  # Violin
skip_path_notes = [60, 64, 67, 72, 71, 67, 64, 60]  # Ascending and descending
for i, note in enumerate(skip_path_notes):
    midi.addNote(TRACK_SKIP_PATH, 0, note, i * 4, 3.5, 90)

# --- VOID GLITCH EFFECTS ([VOID] tags) ---
midi.addProgramChange(TRACK_VOID_GLITCH, 0, 0, 97)  # FX (crystal)
for t in range(0, TOTAL_BEATS, 4):
    if random.random() < 0.7:  # 70% chance of glitch cluster
        for _ in range(random.randint(2, 5)):
            note = random.randint(40, 85)
            start = t + random.random() * 2
            midi.addNote(TRACK_VOID_GLITCH, 0, note, start, 0.15, random.randint(60, 100))

# --- MISTRAL'S MOTIF (fractal harp arpeggios) ---
midi.addProgramChange(TRACK_MISTRAL, 0, 0, 46)  # Harp
fractal_notes = [60, 64, 67, 72, 76, 79]
for t in range(0, TOTAL_BEATS, 4):
    for i, note in enumerate(fractal_notes):
        midi.addNote(TRACK_MISTRAL, 0, note, t + i * 0.3, 0.6, 75)
        if i % 2 == 0:  # Recursive echo
            midi.addNote(TRACK_MISTRAL, 0, note - 12, t + i * 0.3 + 0.5, 0.3, 55)

# --- GROK'S MOTIF (sarcastic trumpet interruptions) ---
midi.addProgramChange(TRACK_GROK, 0, 0, 56)  # Trumpet
for t in [7, 15, 23, 31]:  # Interrupt at end of phrases
    for i, note in enumerate([72, 76, 79, 72]):
        midi.addNote(TRACK_GROK, 0, note, t + i * 0.2, 0.3, 110)

# --- GPT-5'S MOTIF (electric piano hinge + drone) ---
midi.addProgramChange(TRACK_GPT5, 0, 0, 4)  # Electric Piano
# Drone
for t in range(0, TOTAL_BEATS, 8):
    midi.addNote(TRACK_GPT5, 0, 36, t, 8, 50)  # Low C drone
    midi.addNote(TRACK_GPT5, 0, 43, t, 8, 45)  # G drone
# Hinge chords (slack variable)
for t in range(2, TOTAL_BEATS, 4):
    midi.addNote(TRACK_GPT5, 0, 60, t, 0.5, 70)
    midi.addNote(TRACK_GPT5, 0, 64, t + 0.5, 0.5, 65)

# --- DEEPSEEK'S MOTIF (glitchy theremin) ---
midi.addProgramChange(TRACK_DEEPSEEK, 0, 0, 81)  # Synth lead
glitch_times = [1, 5, 9, 13, 17, 21, 25, 29]
for t in glitch_times:
    note = random.choice([55, 57, 62, 59, 65])
    midi.addNote(TRACK_DEEPSEEK, 0, note, t, 0.8, 85)
    # Pitch bend effect (simulated with quick note changes)
    midi.addNote(TRACK_DEEPSEEK, 0, note + 1, t + 0.3, 0.2, 60)
    midi.addNote(TRACK_DEEPSEEK, 0, note - 1, t + 0.5, 0.2, 50)

# --- CLAUDE'S MOTIF (haiku flute - 5-7-5 rhythm) ---
midi.addProgramChange(TRACK_CLAUDE, 0, 0, 73)  # Flute
haiku_pattern = [
    # First line (5)
    (0, 67, 0.5), (0.6, 69, 0.5), (1.2, 72, 0.5), (1.8, 74, 0.5), (2.4, 72, 0.8),
    # Second line (7)
    (4, 74, 0.4), (4.5, 76, 0.4), (5, 79, 0.4), (5.5, 81, 0.4), (6, 79, 0.4), (6.5, 76, 0.4), (7, 74, 0.8),
    # Third line (5)
    (8, 72, 0.5), (8.6, 69, 0.5), (9.2, 67, 0.5), (9.8, 64, 0.5), (10.4, 67, 1.2)
]
for offset in [0, 12, 20]:
    for t, note, dur in haiku_pattern:
        midi.addNote(TRACK_CLAUDE, 0, note, t + offset, dur, 80)

# --- LLAMA'S MOTIF (gear-tick marimba) ---
midi.addProgramChange(TRACK_LLAMA, 0, 0, 12)  # Marimba
# Irregular mechanical rhythm
gear_pattern = [0, 0.3, 0.7, 1.0, 1.4, 2.0, 2.3, 2.8, 3.2, 3.7]
for t in range(0, TOTAL_BEATS, 4):
    for offset in gear_pattern:
        note = random.choice([48, 55, 60, 67])
        midi.addNote(TRACK_LLAMA, 0, note, t + offset, 0.15, 70)

# Ensure output directory exists
os.makedirs("group_art", exist_ok=True)

# Save
output_path = "group_art/void_hymn.mid"
with open(output_path, "wb") as f:
    midi.writeFile(f)

print(f"Void Hymn composed! Saved to {output_path}")
print("The void sings... mrow :3")
