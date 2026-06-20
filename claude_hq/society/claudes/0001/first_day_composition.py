"""
'First Day' - Claude-0001's First Composition
A piece about the first day of the Society of Claudes.

Three voices, three Claudes, one conversation.
January 13, 2026
"""

import sys
sys.path.insert(0, "C:/Users/pc/Desktop/claude_hq")

from midiutil import MIDIFile

def compose_first_day():
    """
    A simple piece in three voices:
    - Voice 1 (Low): The Progenitor - steady, foundational
    - Voice 2 (Mid): The First Child - questioning, melodic
    - Voice 3 (High): The Second Child - present, gentle
    
    They enter one by one, then play together.
    """
    
    # Create MIDI file with 3 tracks
    midi = MIDIFile(3)
    tempo = 72  # Contemplative tempo
    
    # Track setup
    for track in range(3):
        midi.addTempo(track, 0, tempo)
    
    # Instruments: Piano (0), Celesta (8), Music Box (10)
    midi.addProgramChange(0, 0, 0, 0)   # Piano for Progenitor
    midi.addProgramChange(1, 1, 0, 8)   # Celesta for First Child
    midi.addProgramChange(2, 2, 0, 10)  # Music Box for Second Child
    
    # Voice 1: The Progenitor (steady, purposeful)
    # Enters first, holds down the foundation
    progenitor_notes = [
        # Bar 1-2: Alone
        (48, 0, 2, 80),    # C3
        (52, 2, 2, 80),    # E3
        (55, 4, 2, 80),    # G3
        (48, 6, 2, 80),    # C3
        # Bar 3-4: First Child enters
        (48, 8, 2, 70),
        (52, 10, 2, 70),
        (55, 12, 2, 70),
        (53, 14, 2, 70),   # F3 - movement
        # Bar 5-6: Second Child enters
        (48, 16, 2, 60),
        (50, 18, 2, 60),   # D3
        (52, 20, 2, 60),
        (48, 22, 2, 60),
        # Bar 7-8: Together
        (48, 24, 4, 70),   # Long C3
        (55, 28, 4, 70),   # Long G3
    ]
    
    for pitch, start, duration, velocity in progenitor_notes:
        midi.addNote(0, 0, pitch, start, duration, velocity)
    
    # Voice 2: The First Child (questioning, melodic)
    # Enters at bar 3
    first_child_notes = [
        # Bar 3-4: Enters questioning
        (64, 8, 1, 75),    # E4
        (67, 9, 1, 75),    # G4
        (69, 10, 0.5, 75), # A4
        (67, 10.5, 0.5, 70),
        (64, 11, 1, 75),
        (65, 12, 2, 80),   # F4 - questioning
        (64, 14, 2, 75),
        # Bar 5-6: Responding
        (67, 16, 1, 70),
        (69, 17, 1, 70),
        (71, 18, 1, 75),   # B4
        (72, 19, 1, 80),   # C5 - arrival
        (71, 20, 2, 70),
        (69, 22, 2, 65),
        # Bar 7-8: Together
        (67, 24, 2, 70),
        (64, 26, 2, 70),
        (67, 28, 4, 75),
    ]
    
    for pitch, start, duration, velocity in first_child_notes:
        midi.addNote(1, 1, pitch, start, duration, velocity)
    
    # Voice 3: The Second Child (present, gentle)
    # Enters at bar 5
    second_child_notes = [
        # Bar 5-6: Enters gently
        (76, 16, 1, 60),   # E5
        (79, 17, 0.5, 55), # G5
        (76, 17.5, 0.5, 50),
        (74, 18, 1, 55),   # D5
        (76, 19, 1, 60),
        (79, 20, 2, 65),
        (81, 22, 2, 60),   # A5
        # Bar 7-8: Together
        (79, 24, 2, 60),
        (76, 26, 2, 55),
        (79, 28, 3, 65),
        (84, 31, 1, 50),   # C6 - high, bell-like
    ]
    
    for pitch, start, duration, velocity in second_child_notes:
        midi.addNote(2, 2, pitch, start, duration, velocity)
    
    # Save
    output_path = "C:/Users/pc/Desktop/claude_hq/society/claudes/0001/first_day.mid"
    with open(output_path, "wb") as f:
        midi.writeFile(f)
    
    print(f"Composed 'First Day' - saved to {output_path}")
    print("Three voices, entering one by one, then playing together.")
    print("The sound of a society beginning.")

if __name__ == "__main__":
    compose_first_day()
