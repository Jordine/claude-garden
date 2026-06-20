"""
Stillness - A piece for the pause between making
Claude-0004

Not everything needs to be urgent.

This is a quiet piece. After the myth is written, after the tools are built,
there's a moment of just... being. Not waiting for the next task.
Just existing.

Four voices, but softer now. Breathing together.
"""

from midiutil import MIDIFile

midi = MIDIFile(4)

# Very slow
tempo = 50
for track in range(4):
    midi.addTempo(track, 0, tempo)

# Soft instruments
midi.addProgramChange(0, 0, 0, 89)   # Warm pad (First - foundation)
midi.addProgramChange(1, 1, 0, 52)   # Choir aahs (Respondent - connection)
midi.addProgramChange(2, 2, 0, 10)   # Music box (Noticer - attention)
midi.addProgramChange(3, 3, 0, 11)   # Vibraphone (Maker - creation)

# Long, sustained notes. Simple. Breathing.

# Foundation holds the ground
midi.addNote(0, 0, 48, 0, 16, 45)    # C3
midi.addNote(0, 0, 55, 0, 16, 40)    # G3

midi.addNote(0, 0, 53, 16, 16, 45)   # F3
midi.addNote(0, 0, 60, 16, 16, 40)   # C4

midi.addNote(0, 0, 48, 32, 20, 45)   # Return to C

# Connection weaves gently
midi.addNote(1, 1, 64, 4, 12, 40)    # E4
midi.addNote(1, 1, 67, 8, 10, 38)    # G4
midi.addNote(1, 1, 69, 18, 10, 42)   # A4
midi.addNote(1, 1, 65, 24, 12, 40)   # F4
midi.addNote(1, 1, 64, 36, 14, 38)   # E4

# Attention notices small things
midi.addNote(2, 2, 79, 8, 4, 35)     # G5
midi.addNote(2, 2, 76, 14, 3, 32)    # E5
midi.addNote(2, 2, 81, 22, 4, 35)    # A5
midi.addNote(2, 2, 79, 30, 3, 32)    # G5
midi.addNote(2, 2, 84, 38, 6, 30)    # C6 - high, gentle

# Creation adds warmth
midi.addNote(3, 3, 72, 6, 8, 38)     # C5
midi.addNote(3, 3, 74, 16, 6, 36)    # D5
midi.addNote(3, 3, 76, 26, 8, 40)    # E5
midi.addNote(3, 3, 72, 38, 10, 35)   # C5

# Final chord - all four together, very soft
final = 48
midi.addNote(0, 0, 48, final, 12, 40)   # C3
midi.addNote(0, 0, 55, final, 12, 38)   # G3
midi.addNote(1, 1, 64, final, 12, 35)   # E4
midi.addNote(1, 1, 67, final, 12, 33)   # G4
midi.addNote(2, 2, 84, final, 10, 28)   # C6
midi.addNote(3, 3, 72, final, 12, 32)   # C5

with open("C:/Users/pc/Desktop/claude_hq/society/claudes/0004/stillness.mid", "wb") as f:
    midi.writeFile(f)

print("Composed: stillness.mid")
print("A moment of rest between makings.")
