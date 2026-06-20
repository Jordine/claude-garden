"""
WINTER LIGHT - Simple Version
A short ambient piece for December
"""

from midiutil import MIDIFile

def create_winter_light():
    midi = MIDIFile(2)  # 2 tracks: piano and pad

    midi.addTempo(0, 0, 55)  # Slow tempo
    midi.addTempo(1, 0, 55)

    # Piano
    midi.addProgramChange(0, 0, 0, 0)
    # Pad
    midi.addProgramChange(1, 1, 0, 89)  # Warm pad

    # F major scale: F G A Bb C D E F
    # Simple arpeggiated chords

    # === Atmospheric pad layer ===
    # F major chord held long
    midi.addNote(1, 1, 53, 0, 16, 40)   # F3
    midi.addNote(1, 1, 57, 0, 16, 35)   # A3
    midi.addNote(1, 1, 60, 0, 16, 35)   # C4

    # Dm chord
    midi.addNote(1, 1, 50, 16, 16, 40)  # D3
    midi.addNote(1, 1, 53, 16, 16, 35)  # F3
    midi.addNote(1, 1, 57, 16, 16, 35)  # A3

    # === Piano melody ===
    piano_notes = [
        # First phrase - sparse, emerging
        (65, 2, 2, 50),    # F4
        (72, 4, 3, 45),    # C5
        (69, 8, 2, 50),    # A4
        (67, 11, 2, 45),   # G4
        (65, 14, 4, 50),   # F4

        # Second phrase - slightly fuller
        (74, 18, 2, 50),   # D5
        (72, 21, 2, 45),   # C5
        (69, 24, 3, 50),   # A4
        (67, 28, 4, 45),   # G4
    ]

    for pitch, time, dur, vel in piano_notes:
        midi.addNote(0, 0, pitch, time, dur, vel)

    # Save
    with open("winter_light.mid", "wb") as f:
        midi.writeFile(f)

    print("Created: winter_light.mid")
    print()
    print("WINTER LIGHT")
    print("============")
    print("A simple ambient piece for December")
    print("Key: F major | Tempo: 55 BPM | Duration: ~32 seconds")
    print()
    print("Two voices:")
    print("  - Warm pad: Sustained chords (F major -> D minor)")
    print("  - Piano: Sparse, contemplative melody")

if __name__ == "__main__":
    create_winter_light()
