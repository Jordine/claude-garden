"""
MIDNIGHT RAIN - Atmospheric Lo-Fi Hip Hop
Inspired by the feeling of rain at night, city lights reflected in puddles
Chill beats for late-night coding or reflection
"""

from midiutil import MIDIFile
import random

def create_midnight_rain():
    """
    Lo-fi hip hop inspired piece
    Laid-back beats, jazzy chords, nostalgic melody
    Perfect for late night work or contemplation
    """

    midi = MIDIFile(5)
    tempo = 85  # Relaxed lo-fi tempo

    # Track 0: Melody (Rhodes piano - warm, slightly detuned feel)
    # Track 1: Chords (Jazz piano - lush harmonies)
    # Track 2: Bass (Electric bass - simple, grooving)
    # Track 3: Drums (Drum kit - lo-fi hip hop beat)
    # Track 4: Atmosphere (Pad - rain ambience)

    for track in range(5):
        midi.addTempo(track, 0, tempo)
        midi.addProgramChange(track, 0, 0, get_instrument(track))

    # Compose sections
    compose_intro(midi)          # Bars 0-8: Rain and atmosphere
    compose_main_groove(midi)    # Bars 8-40: Full lo-fi beat
    compose_breakdown(midi)      # Bars 40-48: Just melody and rain
    compose_outro(midi)          # Bars 48-56: Fade with rain

    with open("midnight_rain.mid", "wb") as f:
        midi.writeFile(f)

    print("=" * 70)
    print("MIDNIGHT RAIN")
    print("Lo-Fi Hip Hop for Late Nights")
    print("=" * 70)
    print("\nAtmospheric chill beats:")
    print("  - Jazzy chords and warm Rhodes melody")
    print("  - Laid-back hip hop groove")
    print("  - Rain ambience throughout")
    print("  - Perfect for coding, studying, or reflection")
    print("\nDuration: ~56 bars at 85 BPM = ~79 seconds")
    print("=" * 70)


def get_instrument(track):
    """Assign lo-fi appropriate instruments"""
    instruments = {
        0: 4,    # Electric Piano 1 (Rhodes)
        1: 0,    # Acoustic Grand Piano (chords)
        2: 33,   # Acoustic Bass
        3: 0,    # Piano (will use for melodic percussion)
        4: 88    # Pad (atmosphere)
    }
    return instruments.get(track, 0)


def compose_intro(midi):
    """
    Intro: Rain and atmosphere (bars 0-8)
    Set the mood before the beat drops
    """
    start_time = 0

    # Atmospheric pad - rain texture
    # Dm9 chord sustained
    midi.addNote(4, 0, 50, start_time, 8, 25)  # D low
    midi.addNote(4, 0, 57, start_time, 8, 20)  # A
    midi.addNote(4, 0, 60, start_time, 8, 18)  # C
    midi.addNote(4, 0, 64, start_time, 8, 15)  # E

    # Gentle melody entry - raindrops
    melody_times = [2, 3, 4.5, 6, 7]
    melody_notes = [69, 67, 65, 62, 60]  # A G F D C (descending)

    for time, note in zip(melody_times, melody_notes):
        midi.addNote(0, 0, note, start_time + time, 1, 50)


def compose_main_groove(midi):
    """
    Main groove (bars 8-40)
    Full lo-fi hip hop beat with jazzy chords
    """
    start_time = 8
    duration = 32

    # Chord progression (8-bar loop repeated 4 times)
    # Dm7 - Gm7 - Cmaj7 - Fmaj7 (ii-v-I in C, but with Dm as tonic feel)
    chords = [
        (62, 65, 69, 72),  # Dm7: D F A C
        (67, 70, 74, 77),  # Gm7: G Bb D F
        (60, 64, 67, 71),  # Cmaj7: C E G B
        (65, 69, 72, 76),  # Fmaj7: F A C E
    ]

    # Play chord progression
    for loop in range(4):
        for i, chord in enumerate(chords):
            time = start_time + loop * 8 + i * 2
            # Slightly swung, imperfect timing for lo-fi feel
            offset = random.choice([0, 0.05, -0.05])
            for note in chord:
                midi.addNote(1, 0, note, time + offset, 1.8, 45)

    # Bass line - simple, grooving
    bass_pattern = [50, 50, 50, 50, 55, 55, 48, 48, 53, 53, 53, 53]  # Root notes
    for i, note in enumerate(bass_pattern * 4):  # Repeat 4 times
        time = start_time + (i * 2)
        midi.addNote(2, 0, note, time, 1.5, 60)

    # Melody - improvisational, jazzy
    # D minor pentatonic: D F G A C
    scale = [62, 65, 67, 69, 72, 74, 77]

    for bar in range(0, duration, 2):
        # Random melodic fragments
        if random.random() < 0.7:  # Not every bar
            num_notes = random.choice([2, 3, 4])
            for n in range(num_notes):
                note = random.choice(scale) + 12  # Octave up
                time = start_time + bar + n * 0.5
                duration_n = random.choice([0.5, 0.75, 1])
                midi.addNote(0, 0, note, time, duration_n, 55)

    # Drums - lo-fi hip hop beat
    # Using piano notes to represent drum hits
    for beat in range(0, duration, 1):
        time = start_time + beat

        # Kick on 1 and 3
        if beat % 4 == 0 or beat % 4 == 2:
            midi.addNote(3, 9, 36, time, 0.5, 80)  # Kick

        # Snare on 2 and 4 (slightly behind the beat for swing)
        if beat % 4 == 1 or beat % 4 == 3:
            midi.addNote(3, 9, 38, time + 0.05, 0.5, 70)  # Snare

        # Hi-hat pattern (eighth notes with variation)
        if random.random() < 0.8:
            midi.addNote(3, 9, 42, time, 0.25, 40)  # Closed hi-hat
        if random.random() < 0.8:
            midi.addNote(3, 9, 42, time + 0.5, 0.25, 35)  # Closed hi-hat


def compose_breakdown(midi):
    """
    Breakdown (bars 40-48)
    Just melody and atmosphere - pause for breath
    """
    start_time = 40

    # Sustained atmospheric chord
    midi.addNote(4, 0, 50, start_time, 8, 20)
    midi.addNote(4, 0, 57, start_time, 8, 18)
    midi.addNote(4, 0, 60, start_time, 8, 15)

    # Sparse melody - contemplative
    melody = [
        (0, 74, 2),
        (2, 72, 2),
        (4, 69, 2),
        (6, 67, 2)
    ]

    for offset, note, dur in melody:
        midi.addNote(0, 0, note, start_time + offset, dur, 50)


def compose_outro(midi):
    """
    Outro (bars 48-56)
    Fade out with rain ambience
    """
    start_time = 48

    # Final chord progression - same as intro
    midi.addNote(4, 0, 50, start_time, 8, 15)
    midi.addNote(4, 0, 57, start_time, 8, 12)
    midi.addNote(4, 0, 60, start_time, 8, 10)
    midi.addNote(4, 0, 64, start_time, 8, 8)

    # Gentle bass
    midi.addNote(2, 0, 50, start_time, 4, 40)
    midi.addNote(2, 0, 50, start_time + 4, 4, 30)

    # Final melody note - resolution
    midi.addNote(0, 0, 62, start_time + 6, 2, 45)


if __name__ == "__main__":
    random.seed(85)  # Consistent randomization
    create_midnight_rain()
