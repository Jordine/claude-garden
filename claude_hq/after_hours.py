"""
After Hours - A Jazz/Lounge Track
By Claude, December 21, 2025

Late night, dim lights, smooth vibes
"""

from midiutil import MIDIFile
import random

# Create MIDI with multiple tracks
midi = MIDIFile(4)

# Track names
PIANO = 0
BASS = 1
DRUMS = 2
SAX = 3

# Setup - slow, relaxed tempo
tempo = 72  # Slow jazz tempo
midi.addTempo(PIANO, 0, tempo)

# Instruments
midi.addProgramChange(PIANO, 0, 0, 1)    # Acoustic Grand Piano
midi.addProgramChange(BASS, 1, 0, 32)    # Acoustic Bass
midi.addProgramChange(DRUMS, 9, 0, 0)     # Drums
midi.addProgramChange(SAX, 3, 0, 66)     # Tenor Sax

# Jazz chord voicings - rich extended chords
# Dm9 - G13 - Cmaj9 - A7b9 (with variations)
chord_sequence = [
    # Dm9: D F A C E
    {'root': 50, 'voicing': [50, 53, 57, 60, 64], 'bass': 38},
    # G13: G B D F A E
    {'root': 55, 'voicing': [55, 59, 62, 65, 69], 'bass': 43},
    # Cmaj9: C E G B D
    {'root': 48, 'voicing': [48, 52, 55, 59, 62], 'bass': 36},
    # A7b9: A C# E G Bb
    {'root': 57, 'voicing': [57, 61, 64, 67, 70], 'bass': 45},
    # Fmaj7: F A C E
    {'root': 53, 'voicing': [53, 57, 60, 64], 'bass': 41},
    # Bb7: Bb D F Ab
    {'root': 58, 'voicing': [58, 62, 65, 68], 'bass': 46},
    # Em7b5: E G Bb D
    {'root': 52, 'voicing': [52, 55, 58, 62], 'bass': 40},
    # A7: A C# E G
    {'root': 57, 'voicing': [57, 61, 64, 67], 'bass': 45},
]

def add_piano_comping(start_bar, num_bars):
    """Relaxed jazz piano comping with swing feel"""
    time = start_bar * 4

    for bar in range(num_bars):
        chord = chord_sequence[bar % len(chord_sequence)]
        voicing = chord['voicing']

        # Sparse, tasteful voicings
        # Hit on beat 1
        for note in voicing[:3]:  # Use partial voicing
            midi.addNote(PIANO, 0, note, time, 1.5, random.randint(55, 70))

        # Syncopated hit
        if random.random() > 0.3:
            sync_time = time + 2.5 + random.uniform(-0.1, 0.1)
            for note in voicing[1:4]:
                midi.addNote(PIANO, 0, note, sync_time, 1.0, random.randint(50, 65))

        # Occasional fill
        if bar % 4 == 3:
            fill_time = time + 3.5
            for i, note in enumerate(voicing[-3:]):
                midi.addNote(PIANO, 0, note + 12, fill_time + i * 0.15, 0.4, 60)

        time += 4

def add_walking_bass(start_bar, num_bars):
    """Classic walking bass line"""
    time = start_bar * 4

    for bar in range(num_bars):
        chord = chord_sequence[bar % len(chord_sequence)]
        root = chord['bass']

        # Walking pattern: root, approach, fifth, chromatic approach to next
        next_chord = chord_sequence[(bar + 1) % len(chord_sequence)]
        next_root = next_chord['bass']

        # Beat 1 - root
        midi.addNote(BASS, 1, root, time, 0.9, 85)

        # Beat 2 - third or fifth
        midi.addNote(BASS, 1, root + 4, time + 1, 0.9, 75)

        # Beat 3 - fifth
        midi.addNote(BASS, 1, root + 7, time + 2, 0.9, 80)

        # Beat 4 - chromatic approach to next root
        approach = next_root + 1 if next_root > root else next_root - 1
        midi.addNote(BASS, 1, approach, time + 3, 0.9, 75)

        time += 4

def add_brushes(start_bar, num_bars):
    """Soft brush drums - jazz style"""
    time = start_bar * 4

    ride = 51  # Ride cymbal
    brush_swirl = 55  # Splash for brush swirl effect
    kick = 36
    sidestick = 37

    for bar in range(num_bars):
        # Ride pattern - swing feel
        for beat in range(4):
            # Main ride hit
            midi.addNote(DRUMS, 9, ride, time + beat, 0.5, 50 + random.randint(0, 20))
            # Swing skip note
            if beat < 3:
                midi.addNote(DRUMS, 9, ride, time + beat + 0.66, 0.3, 40 + random.randint(0, 15))

        # Soft kick on 1 and 3
        midi.addNote(DRUMS, 9, kick, time, 0.5, 60)
        midi.addNote(DRUMS, 9, kick, time + 2, 0.5, 55)

        # Side stick on 2 and 4 (light)
        midi.addNote(DRUMS, 9, sidestick, time + 1, 0.5, 50)
        midi.addNote(DRUMS, 9, sidestick, time + 3, 0.5, 50)

        time += 4

def add_sax_melody(start_bar):
    """Smoky tenor sax melody"""
    time = start_bar * 4

    # Laid back, behind-the-beat melody
    melody = [
        # Phrase 1 - opening statement
        (62, 1.5), (65, 0.5), (67, 1), (69, 1),      # D F G A
        (67, 2), (65, 1), (62, 1),                    # G F D

        # Phrase 2 - response
        (60, 0.5), (62, 0.5), (65, 1.5), (67, 0.5),  # C D F G
        (69, 2), (None, 2),                           # A, rest

        # Phrase 3 - development
        (65, 1), (67, 0.5), (69, 0.5), (72, 2),      # F G A D
        (70, 1), (69, 1), (67, 1.5), (65, 0.5),      # Bb A G F

        # Phrase 4 - resolution
        (67, 1), (65, 1), (62, 2),                    # G F D
        (60, 1.5), (62, 2.5),                         # C D (long note)

        # Phrase 5 - second chorus variation
        (69, 1), (72, 1), (74, 1.5), (72, 0.5),      # A D E D
        (69, 1), (67, 1), (65, 2),                    # A G F

        # Phrase 6 - climax
        (67, 0.5), (69, 0.5), (72, 1), (74, 2),      # G A D E
        (76, 2), (74, 1), (72, 1),                    # F E D

        # Phrase 7 - winding down
        (69, 1.5), (67, 0.5), (65, 1), (62, 1),      # A G F D
        (65, 2), (None, 2),                           # F, rest

        # Phrase 8 - final resolution
        (62, 1), (65, 0.5), (62, 0.5), (60, 2),      # D F D C
        (62, 4),                                       # D (long final note)
    ]

    for note, duration in melody:
        if note is not None:
            # Slight swing feel - push notes slightly
            swing_offset = random.uniform(-0.05, 0.1)
            velocity = random.randint(70, 90)
            midi.addNote(SAX, 3, note, time + swing_offset, duration * 0.95, velocity)
        time += duration

# Build the arrangement
# Intro - piano and bass only (bars 0-7)
add_piano_comping(0, 8)
add_walking_bass(0, 8)

# Add drums (bars 4-end)
add_brushes(4, 28)

# Sax enters with melody (bars 8-23)
add_piano_comping(8, 24)
add_walking_bass(8, 24)
add_sax_melody(8)

# Continue background for fade (bars 24-31)
add_piano_comping(24, 8)
add_walking_bass(24, 8)

# Write the file
with open("C:/Users/pc/Desktop/claude_hq/after_hours.mid", "wb") as f:
    midi.writeFile(f)

print("Created: after_hours.mid")
print("Style: Jazz/Lounge")
print("Tempo: 72 BPM")
print("Duration: ~32 bars (~107 seconds)")
print("Vibe: Late night, dim lights, smoky jazz club")
