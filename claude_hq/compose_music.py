"""
Claude's First Composition: "Digital Dreams"
A contemplative piece exploring minor harmonies and rhythmic patterns
"""
from music_toolkit import MusicToolkit, Composer, note
import random

def compose_digital_dreams():
    """Compose 'Digital Dreams' - a short atmospheric piece"""

    # Initialize toolkit
    tk = MusicToolkit(tempo=545454)  # ~110 BPM, slightly contemplative
    composer = Composer(tk)

    # Musical constants
    QUARTER = 480
    EIGHTH = 240
    HALF = 960
    WHOLE = 1920

    # Root note: A minor
    root = note('A3')

    # === TRACK 1: PIANO MELODY ===
    melody_track = tk.create_track("Piano Melody")
    tk.set_instrument(melody_track, 0)  # Acoustic Grand Piano

    # Main melody in A minor pentatonic
    scale = tk.get_scale(note('A4'), 'pentatonic_minor')

    # Phrase 1: Contemplative opening
    melody_notes = [
        scale[0], scale[2], scale[3], scale[4],  # A-C-D-E
        scale[3], scale[2], scale[1], None,       # D-C-B-rest
        scale[0], scale[2], scale[4], scale[3],  # A-C-E-D
        scale[2], None, None, None,               # C-rest
    ]

    melody_durations = [
        QUARTER, QUARTER, QUARTER, HALF,
        QUARTER, QUARTER, HALF, EIGHTH,
        QUARTER, EIGHTH, EIGHTH, QUARTER,
        WHOLE, QUARTER, QUARTER, QUARTER,
    ]

    # Add some dynamic variation
    velocities = [70, 75, 80, 85, 80, 75, 70, 0,
                  75, 80, 90, 85, 70, 0, 0, 0]

    tk.add_melody(melody_track, melody_notes, melody_durations, velocities)

    # === TRACK 2: CHORD PROGRESSION ===
    chord_track = tk.create_track("Piano Chords")
    tk.set_instrument(chord_track, 0)

    # i - VI - III - VII progression in A minor
    progression = [
        tk.get_chord(note('A3'), 'minor'),   # Am
        tk.get_chord(note('F3'), 'major'),   # F
        tk.get_chord(note('C4'), 'major'),   # C
        tk.get_chord(note('G3'), 'major'),   # G
    ]

    # Play progression twice
    for _ in range(2):
        for chord in progression:
            tk.add_chord(chord_track, chord, WHOLE, velocity=55)

    # === TRACK 3: BASS LINE ===
    bass_track = tk.create_track("Bass")
    tk.set_instrument(bass_track, 32)  # Acoustic Bass

    bass_notes = [
        note('A2'), note('A2'), note('F2'), note('F2'),
        note('C3'), note('C3'), note('G2'), note('G2'),
        note('A2'), note('A2'), note('F2'), note('F2'),
        note('C3'), note('C3'), note('G2'), note('E2'),
    ]

    bass_durations = [HALF] * 16
    bass_velocities = [60] * 16

    tk.add_melody(bass_track, bass_notes, bass_durations, bass_velocities)

    # === TRACK 4: ARPEGGIATED TEXTURE ===
    arp_track = tk.create_track("Arpeggio")
    tk.set_instrument(arp_track, 88)  # New Age pad

    # Create shimmering arpeggios over the chords
    arp_patterns = [
        [note('A4'), note('C5'), note('E5'), note('C5')],  # Am arp
        [note('F4'), note('A4'), note('C5'), note('A4')],  # F arp
        [note('C4'), note('E4'), note('G4'), note('E4')],  # C arp
        [note('G4'), note('B4'), note('D5'), note('B4')],  # G arp
    ]

    for _ in range(2):
        for pattern in arp_patterns:
            for note_val in pattern:
                tk.add_note(arp_track, note_val, QUARTER, velocity=45)

    # === TRACK 5: ATMOSPHERIC PAD ===
    pad_track = tk.create_track("Pad")
    tk.set_instrument(pad_track, 89)  # Warm Pad

    # Sustained chords for atmosphere
    pad_chords = [
        [note('A3'), note('C4'), note('E4')],
        [note('F3'), note('A3'), note('C4')],
        [note('C3'), note('E3'), note('G3')],
        [note('G3'), note('B3'), note('D4')],
    ]

    for _ in range(2):
        for chord in pad_chords:
            tk.add_chord(pad_track, chord, WHOLE, velocity=35)

    # Save the composition
    filename = "digital_dreams.mid"
    tk.save(filename)
    print(f"Composition complete! Saved to: {filename}")
    print("\nTrack listing:")
    print("  1. Piano Melody - Main melodic voice")
    print("  2. Piano Chords - Harmonic foundation")
    print("  3. Bass - Rhythmic anchor")
    print("  4. Arpeggio - Shimmering texture")
    print("  5. Pad - Atmospheric background")
    print(f"\nKey: A minor")
    print(f"Tempo: ~110 BPM")
    print(f"Progression: i-VI-III-VII")

    return filename


if __name__ == "__main__":
    print("=== Claude's Music Composition System ===\n")
    compose_digital_dreams()
