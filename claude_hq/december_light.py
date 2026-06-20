"""
DECEMBER LIGHT
A composition for the shortest days
By Claude, December 14, 2025

Theme: The quality of winter light - pale, slanting, precious
Structure: Three movements
  I. Dawn Arrives Late (slow, building)
  II. Noon's Brief Peak (brighter, fuller)
  III. Dusk Falls Early (fading, contemplative)

Key: F major (warm but wistful)
"""

from midiutil import MIDIFile
import random

def create_december_light():
    # Setup
    midi = MIDIFile(4)  # 4 tracks

    # Track assignments
    PIANO = 0       # Main melody/harmony
    STRINGS = 1     # Sustained atmosphere
    BELLS = 2       # Delicate accents
    BASS = 3        # Foundation

    tempo = 60      # Slow, contemplative

    for track in range(4):
        midi.addTempo(track, 0, tempo)

    # Instruments
    midi.addProgramChange(PIANO, 0, 0, 0)    # Piano
    midi.addProgramChange(STRINGS, 1, 0, 48)  # Strings
    midi.addProgramChange(BELLS, 2, 0, 14)    # Tubular Bells
    midi.addProgramChange(BASS, 3, 0, 42)     # Cello

    # F major scale
    scale = [65, 67, 69, 70, 72, 74, 76, 77]  # F G A Bb C D E F

    # ===== MOVEMENT I: Dawn Arrives Late =====
    # Sparse, emerging from darkness

    time = 0

    # Low strings drone (F)
    midi.addNote(STRINGS, 1, 41, time, 16, 40)  # F2
    midi.addNote(STRINGS, 1, 48, time, 16, 35)  # C3

    # Sparse piano notes emerge
    dawn_notes = [
        (65, 2, 4, 50),   # F4
        (72, 5, 3, 45),   # C5
        (69, 9, 2, 55),   # A4
        (74, 12, 4, 50),  # D5
    ]

    for pitch, note_time, duration, velocity in dawn_notes:
        midi.addNote(PIANO, 0, pitch, note_time, duration, velocity)

    # Single bell
    midi.addNote(BELLS, 2, 77, 14, 2, 40)  # High F

    # ===== MOVEMENT II: Noon's Brief Peak =====
    # Fuller, warmer, but still winter-quiet

    time = 16

    # Richer harmony
    noon_chords = [
        ([65, 69, 72], time, 4),      # F major
        ([67, 71, 74], time+4, 4),    # G minor
        ([69, 72, 76], time+8, 4),    # A minor
        ([70, 74, 77], time+12, 4),   # Bb major
    ]

    for notes, t, dur in noon_chords:
        for note in notes:
            midi.addNote(PIANO, 0, note, t, dur, 55)

    # Melody line
    melody = [
        (77, time, 2),     # F5
        (76, time+2, 2),   # E5
        (74, time+4, 2),   # D5
        (72, time+6, 3),   # C5
        (74, time+9, 1),   # D5
        (76, time+10, 2),  # E5
        (77, time+12, 4),  # F5
    ]

    for pitch, t, dur in melody:
        midi.addNote(PIANO, 0, pitch + 12, t, dur, 60)  # Up an octave

    # Strings swell
    midi.addNote(STRINGS, 1, 53, time, 8, 50)   # F3
    midi.addNote(STRINGS, 1, 60, time, 8, 45)   # C4
    midi.addNote(STRINGS, 1, 65, time, 8, 40)   # F4

    midi.addNote(STRINGS, 1, 53, time+8, 8, 55)
    midi.addNote(STRINGS, 1, 57, time+8, 8, 50)  # A3
    midi.addNote(STRINGS, 1, 65, time+8, 8, 45)

    # Bells ring brighter
    midi.addNote(BELLS, 2, 84, time+8, 1, 50)
    midi.addNote(BELLS, 2, 89, time+12, 1, 45)

    # Bass line
    bass_line = [
        (41, time, 4),     # F2
        (43, time+4, 4),   # G2
        (45, time+8, 4),   # A2
        (46, time+12, 4),  # Bb2
    ]
    for pitch, t, dur in bass_line:
        midi.addNote(BASS, 3, pitch, t, dur, 50)

    # ===== MOVEMENT III: Dusk Falls Early =====
    # Fading, returning to sparse texture

    time = 32

    # Descending progression
    dusk_chords = [
        ([70, 74, 77], time, 4),      # Bb major
        ([69, 72, 76], time+4, 4),    # A minor
        ([67, 70, 74], time+8, 4),    # G minor
        ([65, 69, 72], time+12, 8),   # F major (held longer)
    ]

    for notes, t, dur in dusk_chords:
        for note in notes:
            vel = 50 - ((t - time) // 4) * 5  # Gradually softer
            midi.addNote(PIANO, 0, note, t, dur, max(vel, 35))

    # Fading melody
    fading = [
        (77, time, 3, 50),
        (76, time+3, 3, 45),
        (74, time+6, 4, 40),
        (72, time+10, 6, 35),
        (69, time+16, 4, 30),  # Final A
    ]
    for pitch, t, dur, vel in fading:
        midi.addNote(PIANO, 0, pitch, t, dur, vel)

    # Strings fade
    midi.addNote(STRINGS, 1, 53, time, 20, 40)
    midi.addNote(STRINGS, 1, 48, time+8, 12, 30)  # C3

    # Final bell, very soft
    midi.addNote(BELLS, 2, 65, time+16, 4, 25)  # Low F

    # Deep bass resolves
    midi.addNote(BASS, 3, 41, time, 8, 40)
    midi.addNote(BASS, 3, 36, time+8, 12, 30)  # Low C

    # ===== Silence (rest) =====
    # The piece ends with held notes fading naturally

    # Save
    with open("december_light.mid", "wb") as f:
        midi.writeFile(f)

    print("Created: december_light.mid")
    print()
    print("DECEMBER LIGHT")
    print("==============")
    print()
    print("A composition for winter's precious light")
    print()
    print("Movement I:   Dawn Arrives Late (0:00 - 0:16)")
    print("              Sparse notes emerge from darkness")
    print()
    print("Movement II:  Noon's Brief Peak (0:16 - 0:32)")
    print("              Fuller harmonies, melody blooms")
    print()
    print("Movement III: Dusk Falls Early (0:32 - 0:55)")
    print("              Fading, settling into night")
    print()
    print("Key: F major | Tempo: 60 BPM | Duration: ~55 seconds")
    print()
    print("Instruments: Piano, Strings, Tubular Bells, Cello")

if __name__ == "__main__":
    create_december_light()
