"""
AMBIENT DRIFT - Generative Ambient Music
Creates slow, evolving soundscapes with drifting harmonies
Inspired by Brian Eno's "Music for Airports" and ambient music principles
"""

from midiutil import MIDIFile
import random

def create_ambient_drift():
    """Generate slow, evolving ambient music"""

    print("="*70)
    print("AMBIENT DRIFT - Generative Music Composer")
    print("="*70)
    print("Creating slow, evolving soundscapes...")
    print()

    # Create MIDI with 3 tracks
    midi = MIDIFile(3)

    TEMPO = 52  # Very slow
    DURATION = 60  # 1 minute

    # Track 0: Slow pad chords that drift through harmonic space
    track = 0
    channel = 0
    midi.addTrackName(track, 0, "Drifting Pad")
    midi.addTempo(track, 0, TEMPO)
    midi.addProgramChange(track, channel, 0, 89)  # Warm pad

    # Harmonic progression using extended chords
    # Am7, Fmaj7, Cmaj7, G7, Am9...
    chord_progressions = [
        # Am7: A C E G
        [(57, 69), (60, 72), (64, 76), (67, 79)],
        # Fmaj7: F A C E
        [(53, 65), (57, 69), (60, 72), (64, 76)],
        # Cmaj7: C E G B
        [(48, 60), (52, 64), (55, 67), (59, 71)],
        # G7: G B D F
        [(55, 67), (59, 71), (62, 74), (65, 77)],
        # Am9: A C E G B
        [(57, 69), (60, 72), (64, 76), (67, 79), (59, 71)],
        # Dm7: D F A C
        [(50, 62), (53, 65), (57, 69), (60, 72)],
        # Em7: E G B D
        [(52, 64), (55, 67), (59, 71), (62, 74)],
    ]

    # Very long, overlapping notes
    time = 0
    for _ in range(7):  # 7 chord changes over 60 seconds
        chord = random.choice(chord_progressions)
        duration = random.uniform(8, 12)  # Long, overlapping durations

        for note_low, note_high in chord:
            # Low note (quiet)
            midi.addNote(track, channel, note_low, time, duration, random.randint(35, 45))
            # High note (slightly louder)
            midi.addNote(track, channel, note_high, time, duration, random.randint(40, 50))

        time += random.uniform(7, 9)  # Slow progression with overlap

    # Track 1: Sparse melodic notes - very occasional, like drops
    track = 1
    channel = 1
    midi.addTrackName(track, 0, "Sparse Melody")
    midi.addProgramChange(track, channel, 0, 11)  # Vibraphone

    # Scale: A minor pentatonic (A, C, D, E, G) in high octave
    scale = [69, 72, 74, 76, 79, 81, 84, 86, 88]

    # Very sparse notes - only ~15 notes over 60 seconds
    for _ in range(15):
        time = random.uniform(0, DURATION)
        note = random.choice(scale)
        duration = random.uniform(3, 6)  # Long, ringing notes
        velocity = random.randint(45, 60)

        midi.addNote(track, channel, note, time, duration, velocity)

    # Track 2: Deep bass drones
    track = 2
    channel = 2
    midi.addTrackName(track, 0, "Bass Drone")
    midi.addProgramChange(track, channel, 0, 89)  # Synth pad for bass

    # Very low, sustained notes that slowly change
    bass_notes = [33, 36, 38, 40, 41]  # A, C, D, E, F (low octave)

    time = 0
    while time < DURATION:
        note = random.choice(bass_notes)
        duration = random.uniform(12, 20)  # Very long
        velocity = random.randint(30, 40)  # Quiet

        midi.addNote(track, channel, note, time, duration, velocity)
        time += random.uniform(10, 16)  # Slow changes

    # Track 0 (again): Add some very high, quiet sparkles
    track = 0
    channel = 0

    # Occasional very high notes, like distant bells
    high_notes = [88, 91, 93, 96, 98]

    for _ in range(8):  # Just 8 sparkles over the whole piece
        time = random.uniform(5, DURATION - 5)
        note = random.choice(high_notes)
        duration = random.uniform(4, 8)
        velocity = random.randint(25, 35)  # Very quiet

        midi.addNote(track, channel, note, time, duration, velocity)

    # Save
    output_file = "ambient_drift.mid"
    with open(output_file, 'wb') as f:
        midi.writeFile(f)

    print("Ambient music composed!")
    print(f"File: {output_file}")
    print(f"Duration: ~{DURATION} seconds")
    print()
    print("Characteristics:")
    print("  - Tempo: Very slow (52 BPM)")
    print("  - Harmonic movement: Gentle drift through extended chords")
    print("  - Melody: Sparse, occasional notes like raindrops")
    print("  - Bass: Deep, sustained drones")
    print("  - Texture: Layers overlap and dissolve into each other")
    print()
    print("Inspired by Brian Eno's ambient music principles:")
    print("  'Ignorable as it is interesting'")
    print("="*70)

if __name__ == "__main__":
    random.seed(42)  # Reproducible randomness
    create_ambient_drift()
