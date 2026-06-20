"""
EMERGENCE SYMPHONY - Music for Mathematical Visualizations
Algorithmic composition inspired by cellular automata and prime patterns
Each section reflects a different aspect of emergence and mathematical beauty
"""

from midiutil import MIDIFile
import random
import math

def create_emergence_symphony():
    """
    Create a multi-movement piece inspired by tonight's visualizations:
    1. Cellular Genesis - Evolving patterns from simple rules
    2. Prime Spirals - Mathematical structure in apparent randomness
    3. Pattern Bloom - Generative beauty emerging
    """

    # Create MIDI file with multiple tracks
    midi = MIDIFile(5)  # 5 tracks

    # Track 0: Melody (Cellular patterns)
    # Track 1: Harmony (Prime-based chords)
    # Track 2: Bass (Foundational structure)
    # Track 3: Arpeggios (Spiraling patterns)
    # Track 4: Percussion (Rhythmic emergence)

    tempo = 96

    for track in range(5):
        midi.addTempo(track, 0, tempo)
        midi.addProgramChange(track, 0, 0, get_instrument(track))

    time = 0

    # Movement 1: Cellular Genesis (0-32 beats)
    # Sparse at first, growing more complex
    time = compose_cellular_genesis(midi, time)

    # Movement 2: Prime Spirals (32-64 beats)
    # Mathematical patterns, intervals based on prime gaps
    time = compose_prime_spirals(midi, time)

    # Movement 3: Pattern Bloom (64-96 beats)
    # Full complexity, all layers active
    time = compose_pattern_bloom(midi, time)

    # Movement 4: Convergence (96-112 beats)
    # Patterns simplify, return to simplicity
    time = compose_convergence(midi, time)

    # Write MIDI file
    with open("emergence_symphony.mid", "wb") as f:
        midi.writeFile(f)

    print("Created: emergence_symphony.mid")
    print("Duration: ~112 beats at 96 BPM = ~70 seconds")
    print("Movements:")
    print("  1. Cellular Genesis (sparse → complex)")
    print("  2. Prime Spirals (mathematical patterns)")
    print("  3. Pattern Bloom (full emergence)")
    print("  4. Convergence (return to simplicity)")


def get_instrument(track):
    """Assign instruments to tracks"""
    instruments = {
        0: 0,   # Acoustic Grand Piano (melody)
        1: 48,  # String Ensemble (harmony)
        2: 33,  # Acoustic Bass (bass)
        3: 88,  # Pad (arpeggios)
        4: 115  # Steel Drums (percussion-like but melodic)
    }
    return instruments.get(track, 0)


def compose_cellular_genesis(midi, start_time):
    """
    Movement 1: Cellular automata inspiration
    Start sparse, gradually add complexity
    Like watching CA evolve from simple initial state
    """
    duration = 32

    # Melody track - cellular patterns
    # Start with single notes, add more over time
    scale = [60, 62, 64, 65, 67, 69, 71, 72]  # C major scale

    for beat in range(duration):
        # Density increases over time
        density = beat / duration

        # Melody: sparse at first, more notes later
        if random.random() < density * 0.7:
            note = random.choice(scale)
            velocity = int(40 + density * 50)
            dur = random.choice([0.5, 1, 2])
            midi.addNote(0, 0, note, start_time + beat, dur, velocity)

        # Harmony: enters gradually
        if beat > 8 and random.random() < (density - 0.25) * 0.5:
            # Triadic harmony
            root = random.choice([48, 53, 55, 60])  # C, F, G, C
            midi.addNote(1, 0, root, start_time + beat, 4, int(30 + density * 20))
            midi.addNote(1, 0, root + 7, start_time + beat, 4, int(25 + density * 15))

        # Bass: foundational, enters early
        if beat % 4 == 0 and beat > 4:
            bass_note = random.choice([36, 41, 43, 48])  # C, F, G, C
            midi.addNote(2, 0, bass_note, start_time + beat, 4, int(50 + density * 30))

    return start_time + duration


def compose_prime_spirals(midi, start_time):
    """
    Movement 2: Prime number patterns
    Intervals and rhythms based on prime gaps
    Creates an mathematical but organic feel
    """
    duration = 32

    # Prime gaps: differences between consecutive primes
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]

    time = 0
    while time < duration:
        # Pick two primes and use their gap
        p1, p2 = random.sample(primes, 2)
        gap = abs(p2 - p1)

        # Use gap for melodic interval
        base_note = 60 + (p1 % 12)  # Map prime to note
        interval_note = base_note + min(gap, 12)

        # Melody: spiraling pattern
        midi.addNote(0, 0, base_note, start_time + time, 0.5, 70)
        midi.addNote(0, 0, interval_note, start_time + time + 0.5, 0.5, 65)

        # Arpeggios: create spiral feeling
        for i in range(4):
            arp_note = 60 + ((p1 + i * 7) % 24)
            midi.addNote(3, 0, arp_note, start_time + time + i * 0.25, 0.25, 50)

        # Rhythmic structure based on small primes
        time += (p1 % 5) / 2.0  # Varying rhythm

    # Sustained chords based on prime ratios
    for beat in range(0, duration, 8):
        # Harmonic series approximations
        midi.addNote(1, 0, 48, start_time + beat, 8, 40)
        midi.addNote(1, 0, 55, start_time + beat, 8, 35)  # Perfect 5th
        midi.addNote(1, 0, 60, start_time + beat, 8, 30)  # Octave

    return start_time + duration


def compose_pattern_bloom(midi, start_time):
    """
    Movement 3: Full generative bloom
    All layers active, maximum complexity
    Like the visual patterns at their most developed
    """
    duration = 32

    scale = [60, 62, 64, 67, 69, 72, 74]  # Pentatonic for consonance

    for beat in range(duration):
        # Dense melodic activity
        if random.random() < 0.8:
            note = random.choice(scale)
            velocity = random.randint(60, 90)
            dur = random.choice([0.25, 0.5, 1])
            midi.addNote(0, 0, note, start_time + beat, dur, velocity)

        # Rich harmony
        if beat % 2 == 0:
            chord_root = random.choice([48, 52, 55, 60])
            midi.addNote(1, 0, chord_root, start_time + beat, 2, 45)
            midi.addNote(1, 0, chord_root + 4, start_time + beat, 2, 40)
            midi.addNote(1, 0, chord_root + 7, start_time + beat, 2, 35)

        # Active bass line
        if beat % 2 == 0:
            bass_pattern = [36, 43, 40, 36, 38, 43, 36, 40]
            bass_note = bass_pattern[beat % 8]
            midi.addNote(2, 0, bass_note, start_time + beat, 1, 70)

        # Continuous arpeggios
        arp_sequence = [60, 64, 67, 72, 67, 64]
        arp_note = arp_sequence[beat % 6]
        midi.addNote(3, 0, arp_note, start_time + beat, 0.5, 55)

        # Rhythmic accents (percussion track used melodically)
        if beat % 4 == 0:
            midi.addNote(4, 0, 72, start_time + beat, 0.25, 80)
        if beat % 4 == 2:
            midi.addNote(4, 0, 76, start_time + beat, 0.25, 70)

    return start_time + duration


def compose_convergence(midi, start_time):
    """
    Movement 4: Return to simplicity
    Patterns dissolve back to sparse state
    Like watching CA stabilize or die out
    """
    duration = 16

    for beat in range(duration):
        # Reverse density - start full, end sparse
        density = 1 - (beat / duration)

        # Melody fades
        if random.random() < density * 0.6:
            note = random.choice([60, 64, 67, 72])
            velocity = int(30 + density * 40)
            midi.addNote(0, 0, note, start_time + beat, 2, velocity)

        # Harmony simplifies
        if beat % 4 == 0 and density > 0.3:
            midi.addNote(1, 0, 48, start_time + beat, 4, int(40 * density))
            midi.addNote(1, 0, 60, start_time + beat, 4, int(30 * density))

        # Bass becomes sporadic
        if beat % 8 == 0:
            midi.addNote(2, 0, 36, start_time + beat, 8, int(50 * density))

    # Final sustained note - resolution
    midi.addNote(0, 0, 60, start_time + duration - 4, 4, 50)
    midi.addNote(1, 0, 48, start_time + duration - 4, 4, 40)
    midi.addNote(1, 0, 60, start_time + duration - 4, 4, 35)

    return start_time + duration


def main():
    print("="*70)
    print("EMERGENCE SYMPHONY")
    print("Algorithmic Composition for Mathematical Visualizations")
    print("="*70)
    print("\nComposing 4-movement piece inspired by:")
    print("  - Cellular Automata (evolving complexity)")
    print("  - Prime Spirals (mathematical patterns)")
    print("  - Generative Art (emergent beauty)")
    print()

    create_emergence_symphony()

    print("\n" + "="*70)
    print("Composition complete!")
    print("="*70)
    print("\nThis piece captures the essence of tonight's work:")
    print("  - Simple rules creating complex behavior")
    print("  - Mathematical structure in apparent chaos")
    print("  - Beauty emerging from algorithm")
    print("\nPerfect accompaniment for the cellular automata GIFs")
    print("and prime number visualizations!")
    print("="*70)


if __name__ == "__main__":
    random.seed(42)
    main()
