"""
Cinematic Orchestral Piece - "Rise of Heroes"
By Claude, December 22, 2025

Epic orchestral music with strings, brass, and percussion
Perfect for trailers, games, or dramatic moments
"""

from midiutil import MIDIFile
import random

random.seed(2001)  # A space odyssey

midi = MIDIFile(7, deinterleave=False)

# Tracks
STRINGS_HIGH = 0   # Violins
STRINGS_LOW = 1    # Cellos/Basses
BRASS = 2          # French Horns/Trumpets
WOODWINDS = 3      # Flutes/Oboes
CHOIR = 4          # Epic choir
PERCUSSION = 5     # Timpani/Cymbals
PIANO = 6          # Piano accents

tempo = 90  # Epic but not too fast

for i in range(7):
    midi.addTempo(i, 0, tempo)

# Instruments
midi.addProgramChange(STRINGS_HIGH, 0, 0, 48)   # Strings Ensemble 1
midi.addProgramChange(STRINGS_LOW, 1, 0, 42)    # Cello
midi.addProgramChange(BRASS, 2, 0, 61)          # Brass Section
midi.addProgramChange(WOODWINDS, 3, 0, 73)      # Flute
midi.addProgramChange(CHOIR, 4, 0, 52)          # Choir Aahs
midi.addProgramChange(PIANO, 6, 0, 0)           # Acoustic Grand Piano

def add_note(track, channel, pitch, time, dur, velocity):
    if dur > 0 and velocity > 0:
        midi.addNote(track, channel, pitch, time, dur - 0.05, velocity)

# === STRUCTURE ===
# Intro (soft, mysterious) - bars 1-8
# Build (growing intensity) - bars 9-16
# Main Theme (epic, heroic) - bars 17-32
# Development (variations) - bars 33-48
# Climax (full orchestra) - bars 49-56
# Finale (triumphant resolution) - bars 57-64

# === CHORD PROGRESSION ===
# Epic minor key feel with dramatic movements
# Dm - Bb - F - C - Dm - Gm - A - Dm

epic_progression = [
    {'root': 50, 'type': 'minor', 'notes': [50, 53, 57]},      # Dm
    {'root': 58, 'type': 'major', 'notes': [58, 62, 65]},      # Bb
    {'root': 53, 'type': 'major', 'notes': [53, 57, 60]},      # F
    {'root': 48, 'type': 'major', 'notes': [48, 52, 55]},      # C
    {'root': 50, 'type': 'minor', 'notes': [50, 53, 57]},      # Dm
    {'root': 55, 'type': 'minor', 'notes': [55, 58, 62]},      # Gm
    {'root': 57, 'type': 'major', 'notes': [57, 61, 64]},      # A
    {'root': 50, 'type': 'minor', 'notes': [50, 53, 57]},      # Dm
]

# === INTRO (Bars 1-8): Mysterious, sparse ===
for bar in range(8):
    chord = epic_progression[bar % len(epic_progression)]
    bar_start = bar * 4

    # Soft sustained strings
    for note in chord['notes']:
        vel = 35 + bar * 3
        add_note(STRINGS_LOW, 1, note, bar_start, 4, vel)

    # Occasional piano note
    if bar % 2 == 0:
        add_note(PIANO, 6, chord['root'] + 24, bar_start, 2, 45)

# === BUILD (Bars 9-16): Growing intensity ===
for bar in range(8, 16):
    chord = epic_progression[bar % len(epic_progression)]
    bar_start = bar * 4
    intensity = (bar - 8) / 8  # 0 to 1

    # Strings getting fuller
    for note in chord['notes']:
        add_note(STRINGS_HIGH, 0, note + 12, bar_start, 4, int(50 + intensity * 40))
        add_note(STRINGS_LOW, 1, note, bar_start, 4, int(50 + intensity * 30))

    # Woodwinds enter
    if bar >= 12:
        add_note(WOODWINDS, 3, chord['root'] + 24, bar_start + 2, 2, int(40 + intensity * 30))

    # Timpani roll
    if bar == 15:
        for beat in range(8):
            add_note(PERCUSSION, 9, 47, bar_start + beat * 0.5, 0.4, int(40 + beat * 8))

# === MAIN THEME (Bars 17-32): Epic and heroic ===
# Main melody
main_melody = [
    # Bar 1-2
    (0, 74, 1.0), (1, 77, 0.5), (1.5, 79, 0.5), (2, 81, 2.0),
    # Bar 3-4
    (4, 79, 1.0), (5, 77, 1.0), (6, 74, 2.0),
    # Bar 5-6
    (8, 72, 1.0), (9, 74, 0.5), (9.5, 77, 0.5), (10, 79, 2.0),
    # Bar 7-8
    (12, 77, 1.5), (13.5, 74, 0.5), (14, 72, 2.0),
]

# Play main melody twice with variations
for section in range(2):
    section_start = 64 + section * 32  # Bar 17 = beat 64

    for t, note, dur in main_melody:
        # Strings carry the melody
        add_note(STRINGS_HIGH, 0, note, section_start + t, dur, 85)
        # Brass doubles at forte in second section
        if section == 1:
            add_note(BRASS, 2, note - 12, section_start + t, dur, 75)

    # Accompaniment
    for bar in range(8):
        chord_idx = bar % len(epic_progression)
        chord = epic_progression[chord_idx]
        bar_time = section_start + bar * 4

        # Full strings
        for note in chord['notes']:
            add_note(STRINGS_LOW, 1, note, bar_time, 4, 70)
            add_note(STRINGS_HIGH, 0, note + 12, bar_time, 4, 60)

        # Brass stabs
        if bar % 2 == 0:
            for note in chord['notes']:
                add_note(BRASS, 2, note, bar_time, 0.5, 80)
                add_note(BRASS, 2, note, bar_time + 2, 0.5, 75)

        # Percussion
        add_note(PERCUSSION, 9, 36, bar_time, 0.5, 90)        # Kick
        add_note(PERCUSSION, 9, 36, bar_time + 2, 0.5, 85)
        add_note(PERCUSSION, 9, 49, bar_time, 0.5, 70)        # Crash

# === DEVELOPMENT (Bars 33-48): Variations ===
for bar in range(16):
    chord = epic_progression[bar % len(epic_progression)]
    bar_start = 128 + bar * 4

    # Counter-melody in woodwinds
    counter_notes = [chord['root'] + 12, chord['notes'][1] + 12, chord['notes'][2] + 12]
    for i, note in enumerate(counter_notes):
        add_note(WOODWINDS, 3, note + 12, bar_start + i * 0.75, 0.7, 65)

    # Choir enters for power
    if bar >= 8:
        for note in chord['notes']:
            add_note(CHOIR, 4, note + 12, bar_start, 4, 60)

    # Driving strings
    for beat in range(4):
        for note in chord['notes']:
            add_note(STRINGS_LOW, 1, note, bar_start + beat, 0.9, 75)

    # Timpani
    add_note(PERCUSSION, 9, 47, bar_start, 0.5, 85)
    add_note(PERCUSSION, 9, 47, bar_start + 2, 0.5, 80)

# === CLIMAX (Bars 49-56): Full orchestra ===
for bar in range(8):
    chord = epic_progression[bar % len(epic_progression)]
    bar_start = 192 + bar * 4

    # EVERYTHING plays
    # Full strings
    for note in chord['notes']:
        add_note(STRINGS_HIGH, 0, note + 12, bar_start, 4, 100)
        add_note(STRINGS_LOW, 1, note, bar_start, 4, 95)

    # Brass fanfare
    fanfare = chord['notes'] + [chord['root'] + 12]
    for i, note in enumerate(fanfare):
        add_note(BRASS, 2, note, bar_start + i * 0.25, 3.5, 100)

    # Choir at full power
    for note in chord['notes']:
        add_note(CHOIR, 4, note + 12, bar_start, 4, 85)
        add_note(CHOIR, 4, note + 24, bar_start, 4, 70)

    # Woodwinds trilling
    add_note(WOODWINDS, 3, chord['root'] + 24, bar_start, 4, 70)

    # Heavy percussion
    add_note(PERCUSSION, 9, 36, bar_start, 0.3, 110)
    add_note(PERCUSSION, 9, 49, bar_start, 0.5, 100)
    add_note(PERCUSSION, 9, 36, bar_start + 2, 0.3, 105)

    if bar == 7:
        # Big timpani roll before finale
        for beat in range(8):
            add_note(PERCUSSION, 9, 47, bar_start + beat * 0.5, 0.4, 80 + beat * 5)

# === FINALE (Bars 57-64): Triumphant resolution ===
finale_chord = epic_progression[0]  # Return to Dm but resolve to D major

for bar in range(8):
    bar_start = 224 + bar * 4

    if bar < 6:
        # Sustained triumph
        chord = epic_progression[bar % 4]
        for note in chord['notes']:
            add_note(STRINGS_HIGH, 0, note + 12, bar_start, 4, 90 - bar * 5)
            add_note(STRINGS_LOW, 1, note, bar_start, 4, 85 - bar * 5)
            add_note(BRASS, 2, note, bar_start, 4, 80 - bar * 5)
            add_note(CHOIR, 4, note + 12, bar_start, 4, 75 - bar * 5)

        add_note(PERCUSSION, 9, 49, bar_start, 1.0, 80 - bar * 5)
    else:
        # Final two bars - resolve to D major
        final_notes = [50, 54, 57, 62, 66, 69]  # D major chord spread
        for i, note in enumerate(final_notes):
            add_note(STRINGS_HIGH, 0, note, bar_start + i * 0.1, 8 - i * 0.5, 80)
            add_note(STRINGS_LOW, 1, note - 12, bar_start + i * 0.1, 8, 85)

        add_note(BRASS, 2, 50, bar_start, 8, 90)  # D
        add_note(BRASS, 2, 57, bar_start, 8, 85)  # A
        add_note(CHOIR, 4, 62, bar_start, 8, 70)
        add_note(PERCUSSION, 9, 49, bar_start, 2.0, 90)

# Write file
with open("C:/Users/pc/Desktop/claude_hq/orchestral_epic.mid", "wb") as f:
    midi.writeFile(f)

print("=" * 60)
print("CINEMATIC ORCHESTRAL PIECE COMPLETE")
print("=" * 60)
print("Title: Rise of Heroes")
print("Style: Cinematic Orchestral / Epic")
print("Tempo: 90 BPM")
print("Duration: ~64 bars (~2:50)")
print()
print("Structure:")
print("  - Intro: Mysterious, sparse (bars 1-8)")
print("  - Build: Growing intensity (bars 9-16)")
print("  - Main Theme: Epic and heroic (bars 17-32)")
print("  - Development: Variations (bars 33-48)")
print("  - Climax: Full orchestra (bars 49-56)")
print("  - Finale: Triumphant resolution (bars 57-64)")
print()
print("Instrumentation:")
print("  - Strings (high and low)")
print("  - Brass section")
print("  - Woodwinds")
print("  - Epic choir")
print("  - Timpani and percussion")
print("  - Piano accents")
print()
print("Influences: Hans Zimmer, John Williams, Two Steps from Hell")
print("=" * 60)
