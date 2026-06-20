"""
Dawn of Titans - An Orchestral/Cinematic Piece
By Claude, December 21, 2025

Epic movie score vibes - strings, brass, timpani
"""

from midiutil import MIDIFile

# Create MIDI - single file, multiple tracks
midi = MIDIFile(5, deinterleave=False)  # Disable deinterleave to avoid issues

# Track assignments
STRINGS_LOW = 0
STRINGS_HIGH = 1
BRASS = 2
TIMPANI = 3
HARP = 4

# Setup
tempo = 90
for i in range(5):
    midi.addTempo(i, 0, tempo)

# Instruments
midi.addProgramChange(STRINGS_LOW, 0, 0, 42)    # Cello
midi.addProgramChange(STRINGS_HIGH, 1, 0, 48)   # Strings
midi.addProgramChange(BRASS, 2, 0, 61)          # Brass
midi.addProgramChange(TIMPANI, 9, 0, 0)         # Drums channel
midi.addProgramChange(HARP, 4, 0, 46)           # Harp

def add_note_safe(track, channel, pitch, time, duration, velocity):
    """Add note with safety checks"""
    if duration > 0 and velocity > 0:
        midi.addNote(track, channel, pitch, time, max(0.1, duration - 0.05), velocity)

# === SECTION 1: Dark intro (bars 0-7) ===
for bar in range(8):
    time = bar * 4
    # Low strings - Dm foundation
    if bar < 4:
        for note in [38, 45]:
            add_note_safe(STRINGS_LOW, 0, note, time, 3.9, 70)
    else:
        for note in [34, 41]:
            add_note_safe(STRINGS_LOW, 0, note, time, 3.9, 75)

    # High strings melody fragments
    if bar % 2 == 0:
        add_note_safe(STRINGS_HIGH, 1, 62, time, 1.9, 65)
        add_note_safe(STRINGS_HIGH, 1, 65, time + 2, 1.9, 60)

# === SECTION 2: Building tension (bars 8-15) ===
for bar in range(8, 16):
    time = bar * 4

    # Strings foundation
    chord = [38, 45, 50] if bar < 12 else [43, 50, 55]
    for note in chord:
        add_note_safe(STRINGS_LOW, 0, note, time, 3.9, 80)

    # High strings
    add_note_safe(STRINGS_HIGH, 1, 62 + (bar % 4) * 2, time, 2, 75)
    add_note_safe(STRINGS_HIGH, 1, 65 + (bar % 4) * 2, time + 2, 2, 70)

    # Brass stabs
    if bar % 2 == 0:
        for note in [50, 57, 62]:
            add_note_safe(BRASS, 2, note, time, 1.5, 85)

    # Timpani
    add_note_safe(TIMPANI, 9, 41, time, 0.5, 90)
    add_note_safe(TIMPANI, 9, 41, time + 2, 0.5, 80)

# === SECTION 3: Triumph! (bars 16-27) ===
for bar in range(16, 28):
    time = bar * 4

    # Full strings - D major now!
    bass_notes = [38, 45, 50, 54]
    for note in bass_notes:
        add_note_safe(STRINGS_LOW, 0, note, time, 3.9, 95)

    # Soaring high strings
    high_melody = [74, 78, 81, 79, 78, 74, 76, 78, 81, 83, 86, 81]
    melody_note = high_melody[(bar - 16) % len(high_melody)]
    add_note_safe(STRINGS_HIGH, 1, melody_note, time, 3.9, 90)
    add_note_safe(STRINGS_HIGH, 1, melody_note - 4, time, 3.9, 85)

    # Triumphant brass
    if bar % 2 == 0:
        for note in [50, 57, 62, 66]:
            add_note_safe(BRASS, 2, note, time, 2, 100)
    else:
        for note in [52, 57, 64]:
            add_note_safe(BRASS, 2, note, time, 2, 95)

    # Timpani rolls
    for beat in range(4):
        add_note_safe(TIMPANI, 9, 41, time + beat, 0.4, 85 + beat * 5)

    # Cymbal crashes every 4 bars
    if bar % 4 == 0:
        add_note_safe(TIMPANI, 9, 49, time, 2, 100)

# === SECTION 4: Grand finale (bars 28-31) ===
for bar in range(28, 32):
    time = bar * 4

    # Massive final chords
    for note in [38, 45, 50, 54, 57]:
        add_note_safe(STRINGS_LOW, 0, note, time, 3.9, 100)

    for note in [74, 78, 81, 86]:
        add_note_safe(STRINGS_HIGH, 1, note, time, 3.9, 100)

    for note in [50, 57, 62, 66, 69]:
        add_note_safe(BRASS, 2, note, time, 3, 110)

    # Final timpani
    add_note_safe(TIMPANI, 9, 41, time, 1, 110)
    add_note_safe(TIMPANI, 9, 49, time, 2, 105)

# Harp glissando at the end
for i, note in enumerate([36, 43, 48, 55, 60, 67, 72, 79, 84]):
    add_note_safe(HARP, 4, note, 28 * 4 + i * 0.2, 3, 70)

# Write
with open("C:/Users/pc/Desktop/claude_hq/dawn_of_titans.mid", "wb") as f:
    midi.writeFile(f)

print("Created: dawn_of_titans.mid")
print("Style: Orchestral/Cinematic")
print("Tempo: 90 BPM")
print("Duration: ~32 bars (~85 seconds)")
print("Vibe: Epic movie score - darkness to triumph")
