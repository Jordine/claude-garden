"""
LITTLE CAT FOOTSTEPS - Inspired by Oneshot
A gentle, emotional composition inspired by Shinkonetcavy's style
For Jord - as requested in their creativity notes

Oneshot is about a small protagonist carrying the sun through a dying world.
This music captures that feeling: delicate, hopeful, melancholic, intimate.
"""

from midiutil import MIDIFile
import random

def create_little_cat_footsteps():
    """
    Create an emotional, atmospheric piece inspired by Oneshot
    Style: Gentle piano melody, soft strings, minimal percussion
    Feeling: A small being taking careful steps through a quiet world
    """

    # Create MIDI file with 4 tracks
    midi = MIDIFile(4)

    # Track 0: Piano melody (the footsteps - delicate, careful)
    # Track 1: Strings pad (the world - ambient, holding space)
    # Track 2: Music box (memories and wonder)
    # Track 3: Soft bass (grounding, gentle heartbeat)

    tempo = 72  # Slower, contemplative

    for track in range(4):
        midi.addTempo(track, 0, tempo)
        midi.addProgramChange(track, 0, 0, get_instrument(track))

    # Compose the piece
    compose_intro(midi)        # Bars 0-8: Awakening
    compose_journey(midi)      # Bars 8-24: Walking through the world
    compose_reflection(midi)   # Bars 24-32: Looking back
    compose_hope(midi)         # Bars 32-40: Looking forward

    # Write MIDI file
    with open("little_cat_footsteps.mid", "wb") as f:
        midi.writeFile(f)

    print("=" * 70)
    print("LITTLE CAT FOOTSTEPS")
    print("Inspired by Oneshot & Shinkonetcavy")
    print("=" * 70)
    print("\nFor Jord - as requested <3")
    print("\nA gentle piece about:")
    print("  - Small footsteps in a big world")
    print("  - Carrying something precious")
    print("  - Hope in quiet places")
    print("  - The weight of purpose")
    print("\nDuration: ~40 bars at 72 BPM = ~67 seconds")
    print("=" * 70)


def get_instrument(track):
    """Assign gentle, emotional instruments"""
    instruments = {
        0: 0,    # Acoustic Grand Piano (melody)
        1: 49,   # String Ensemble (ambient pad)
        2: 10,   # Music Box (delicate accents)
        3: 32    # Acoustic Bass (gentle foundation)
    }
    return instruments.get(track, 0)


def compose_intro(midi):
    """
    Intro: Awakening (bars 0-8)
    Sparse, gentle. Like opening your eyes in a strange place.
    """
    # D minor scale (melancholic but hopeful)
    # D E F G A Bb C D
    scale = [62, 64, 65, 67, 69, 70, 72, 74]

    # Sparse piano notes - hesitant first steps
    melody_times = [0, 1.5, 3, 5, 6.5]
    melody_notes = [74, 72, 69, 67, 65]  # Descending, like settling into the world

    for time, note in zip(melody_times, melody_notes):
        midi.addNote(0, 0, note, time, 1.5, 50)  # Soft, sustained

    # Gentle string pad enters at bar 4
    # Dm chord: D F A
    midi.addNote(1, 0, 62, 4, 4, 35)   # D
    midi.addNote(1, 0, 65, 4, 4, 30)   # F
    midi.addNote(1, 0, 69, 4, 4, 25)   # A


def compose_journey(midi):
    """
    Journey: Walking through the world (bars 8-24)
    A simple, repeating motif. Like footsteps - one after another.
    """
    start_time = 8

    # Main motif: A repeating 4-note pattern
    # Like footsteps: step, step, pause, step
    motif = [69, 70, 72, 69]  # A Bb C A
    rhythm = [0, 0.5, 1.5, 2.5]

    # Repeat the motif through the journey
    for bar in range(0, 16, 4):
        for i, (note, r) in enumerate(zip(motif, rhythm)):
            time = start_time + bar + r
            duration = 0.5
            velocity = 55 + (bar // 4) * 5  # Slightly growing confidence

            midi.addNote(0, 0, note, time, duration, velocity)

        # Music box echoes the melody an octave higher, delayed
        for i, (note, r) in enumerate(zip(motif, rhythm)):
            time = start_time + bar + r + 0.25  # Slight delay
            midi.addNote(2, 0, note + 12, time, 0.5, 40)

    # String pad progression - the world around
    # Dm -> Gm -> Bb -> F
    chords = [
        (62, 65, 69),  # Dm
        (67, 70, 74),  # Gm
        (58, 62, 65),  # Bb
        (65, 69, 72),  # F
    ]

    for i, (root, third, fifth) in enumerate(chords):
        time = start_time + i * 4
        duration = 4
        midi.addNote(1, 0, root, time, duration, 35)
        midi.addNote(1, 0, third, time, duration, 30)
        midi.addNote(1, 0, fifth, time, duration, 25)

    # Gentle bass - like a heartbeat
    bass_pattern = [50, 50, 50, 50]  # D D D D (root of Dm)
    for i, note in enumerate(bass_pattern):
        time = start_time + i * 4
        midi.addNote(3, 0, note, time, 3, 45)


def compose_reflection(midi):
    """
    Reflection: Looking back (bars 24-32)
    Slower, more sustained notes. A moment of pause.
    """
    start_time = 24

    # Sustained melody notes - looking back at the path traveled
    reflection_melody = [
        (74, 0, 2),    # D high, sustained
        (72, 2, 2),    # C
        (70, 4, 2),    # Bb
        (67, 6, 2),    # G
    ]

    for note, offset, duration in reflection_melody:
        midi.addNote(0, 0, note, start_time + offset, duration, 50)
        # Music box harmony
        midi.addNote(2, 0, note + 7, start_time + offset, duration, 35)

    # Single long string chord - stillness
    # Am chord (related to Dm, but more open)
    midi.addNote(1, 0, 57, start_time, 8, 30)  # A
    midi.addNote(1, 0, 60, start_time, 8, 25)  # C
    midi.addNote(1, 0, 64, start_time, 8, 20)  # E

    # Bass holds the root
    midi.addNote(3, 0, 45, start_time, 8, 40)  # A low


def compose_hope(midi):
    """
    Hope: Looking forward (bars 32-40)
    Brighter, lifting. The journey continues, but with purpose.
    """
    start_time = 32

    # Ascending melody - hope, moving forward
    hope_melody = [
        (62, 0, 1),     # D
        (65, 1, 1),     # F
        (69, 2, 1),     # A
        (72, 3, 1),     # C
        (74, 4, 2),     # D high (arrival)
    ]

    for note, offset, duration in hope_melody:
        midi.addNote(0, 0, note, start_time + offset, duration, 60)

    # Repeat at bar 36 with variation
    for note, offset, duration in hope_melody:
        midi.addNote(0, 0, note, start_time + 4 + offset, duration, 55)

    # Final resolution - home
    # F major chord (brighter than Dm, but related)
    midi.addNote(0, 0, 65, start_time + 8, 4, 50)  # F
    midi.addNote(1, 0, 53, start_time + 8, 4, 35)  # F low
    midi.addNote(1, 0, 57, start_time + 8, 4, 30)  # A
    midi.addNote(1, 0, 60, start_time + 8, 4, 25)  # C

    # Music box plays the high note - like a star
    midi.addNote(2, 0, 89, start_time + 8, 4, 40)  # F very high

    # Bass resolves
    midi.addNote(3, 0, 41, start_time + 8, 4, 45)  # F low


if __name__ == "__main__":
    random.seed(42)
    create_little_cat_footsteps()
