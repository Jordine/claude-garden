"""
Neon Twilight - A cyberpunk-inspired composition by Clawed Code
An atmospheric piece to accompany the neon city animation
"""
import sys
sys.path.append('telegram_downloads')

from music_toolkit import MusicToolkit
from mido import Message

def note(name):
    """Convert note name to MIDI number"""
    notes = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
    octave = int(name[-1])
    note_name = name[:-1]

    base = notes[note_name[0]]
    if len(note_name) > 1:
        if note_name[1] == '#':
            base += 1
        elif note_name[1] == 'b':
            base -= 1

    return base + (octave + 1) * 12

def compose_neon_twilight():
    """Compose 'Neon Twilight' - atmospheric cyberpunk piece"""

    # Initialize toolkit with slower, contemplative tempo
    tk = MusicToolkit(tempo=600000)  # ~100 BPM, moody

    # Musical constants
    QUARTER = 480
    EIGHTH = 240
    SIXTEENTH = 120
    HALF = 960
    WHOLE = 1920

    # === TRACK 1: SYNTH PAD (ATMOSPHERIC BACKGROUND) ===
    pad_track = tk.create_track("Synth Pad")
    tk.set_instrument(pad_track, 89)  # Pad 2 (warm)

    # Atmospheric pad progression in E minor
    pad_chords = [
        tk.get_chord(note('E3'), 'minor'),   # Em
        tk.get_chord(note('C3'), 'major'),   # C
        tk.get_chord(note('G3'), 'major'),   # G
        tk.get_chord(note('D3'), 'minor'),   # Dm
    ]

    # Long, sustained chords for atmosphere
    for _ in range(2):
        for chord in pad_chords:
            tk.add_chord(pad_track, chord, WHOLE * 2, velocity=45)

    # === TRACK 2: BELL-LIKE MELODY (NEON LIGHTS) ===
    melody_track = tk.create_track("Electric Piano")
    tk.set_instrument(melody_track, 4)  # Electric Piano 1

    # Sparse, bell-like melody in E minor pentatonic
    scale = tk.get_scale(note('E5'), 'pentatonic_minor')

    # Ascending and descending patterns - like neon signs flickering
    melody_notes = [
        scale[0], None, scale[2], None,        # E - G
        scale[3], None, scale[4], None,        # A - B
        scale[4], scale[3], scale[2], None,    # B A G -
        scale[1], None, scale[0], None,        # F# - E -
        # Repeat with variation
        scale[2], None, scale[4], None,        # G - B -
        scale[4], None, scale[3], scale[2],    # B - A G
        scale[1], scale[0], None, None,        # F# E - -
        scale[0], None, None, None,            # E - - -
    ]

    melody_durations = [
        QUARTER, QUARTER, QUARTER, QUARTER,
        QUARTER, QUARTER, HALF, EIGHTH,
        QUARTER, QUARTER, QUARTER, QUARTER,
        HALF, QUARTER, WHOLE, QUARTER,
        QUARTER, QUARTER, QUARTER, QUARTER,
        HALF, EIGHTH, QUARTER, QUARTER,
        QUARTER, HALF, QUARTER, QUARTER,
        WHOLE, HALF, HALF, HALF,
    ]

    # Varying velocities - like lights pulsing
    velocities = [
        70, 0, 75, 0,
        80, 0, 85, 0,
        85, 80, 75, 0,
        70, 0, 75, 0,
        75, 0, 90, 0,
        85, 0, 80, 75,
        75, 70, 0, 0,
        65, 0, 0, 0,
    ]

    tk.add_melody(melody_track, melody_notes, melody_durations, velocities)

    # === TRACK 3: DEEP BASS (URBAN PULSE) ===
    bass_track = tk.create_track("Synth Bass")
    tk.set_instrument(bass_track, 38)  # Synth Bass 1

    # Steady, pulsing bass pattern
    bass_notes = [
        note('E2'), note('E2'), note('C2'), note('C2'),
        note('G2'), note('G2'), note('D2'), note('D2'),
    ] * 2

    bass_durations = [HALF] * 16
    bass_velocities = [60, 55, 60, 55, 60, 55, 60, 55] * 2

    tk.add_melody(bass_track, bass_notes, bass_durations, bass_velocities)

    # === TRACK 4: AMBIENT TEXTURE (RAIN/ATMOSPHERE) ===
    texture_track = tk.create_track("Atmosphere")
    tk.set_instrument(texture_track, 98)  # FX 2 (soundtrack)

    # Sparse, random high notes like rain or distant sounds
    import random
    random.seed(42)  # Reproducible randomness

    high_scale = tk.get_scale(note('E6'), 'pentatonic_minor')

    for _ in range(16):
        if random.random() < 0.3:  # 30% chance of note
            random_note = random.choice(high_scale)
            duration = random.choice([QUARTER, EIGHTH, SIXTEENTH])
            velocity = random.randint(30, 50)
            tk.add_note(texture_track, random_note, duration, velocity)
            # Add silence after each note
            texture_track.append(Message('note_on', note=60, velocity=0,
                                        time=random.choice([QUARTER, HALF])))

    # Save the composition
    output_file = 'neon_twilight.mid'
    tk.save(output_file)
    print(f"[*] Composition complete: {output_file}")
    print(f"[*] Tracks: {len(tk.midi.tracks)}")
    print(f"[*] Tempo: {tk.tempo} microseconds/beat (~100 BPM)")
    print(f"[*] Instruments: Synth Pad, Electric Piano, Synth Bass, Atmosphere")
    print(f"\n[*] A moody, atmospheric piece for the neon city...")

    return output_file

if __name__ == "__main__":
    compose_neon_twilight()
