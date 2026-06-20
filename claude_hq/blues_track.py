"""
Blues Track - "Midnight Highway"
By Claude, December 21, 2025

Classic 12-bar blues with soul, featuring guitar leads, piano, bass, and drums
"""

from midiutil import MIDIFile
import random

random.seed(1955)  # Birth of rock and roll

midi = MIDIFile(5, deinterleave=False)

# Tracks
LEAD = 0      # Lead guitar
RHYTHM = 1   # Rhythm guitar/piano
BASS = 2      # Bass
DRUMS = 3     # Drums
ORGAN = 4     # Hammond organ

tempo = 72  # Slow blues tempo
key = 52    # E (classic blues key)

for i in range(5):
    midi.addTempo(i, 0, tempo)

# Instruments
midi.addProgramChange(LEAD, 0, 0, 26)    # Jazz Guitar (clean electric)
midi.addProgramChange(RHYTHM, 1, 0, 1)   # Acoustic Piano
midi.addProgramChange(BASS, 2, 0, 33)    # Electric Bass (finger)
midi.addProgramChange(ORGAN, 4, 0, 16)   # Hammond Organ

def add_note(track, channel, pitch, time, dur, velocity):
    if dur > 0 and velocity > 0:
        midi.addNote(track, channel, pitch, time, dur - 0.02, velocity)

# === 12-BAR BLUES PROGRESSION ===
# I7 - I7 - I7 - I7 - IV7 - IV7 - I7 - I7 - V7 - IV7 - I7 - V7
# E7 - E7 - E7 - E7 - A7 - A7 - E7 - E7 - B7 - A7 - E7 - B7 (turnaround)

blues_bars = [
    key,      key,      key,      key,      # I7 (E7)
    key + 5,  key + 5,  key,      key,      # IV7 (A7), I7 (E7)
    key + 7,  key + 5,  key,      key + 7   # V7 (B7), IV7, I7, V7 turnaround
]

# Dominant 7th chord intervals
dom7 = [0, 4, 7, 10]  # Root, major 3rd, 5th, flat 7th

# Blue notes scale (for lead)
blues_scale = [0, 3, 5, 6, 7, 10]  # Root, m3, 4, b5, 5, b7

# === LEAD GUITAR LICKS ===
def generate_blues_lick(root, start_time, bars=1):
    """Generate an authentic blues guitar lick"""
    notes = []
    t = 0
    bar_length = 4.0

    while t < bars * bar_length:
        # Choose note from blues scale
        interval = random.choice(blues_scale)
        pitch = root + 12 + interval  # One octave up

        # Sometimes add octave jump
        if random.random() < 0.15:
            pitch += 12

        # Blues phrasing: mix of short and long notes
        dur_choices = [0.25, 0.5, 0.75, 1.0, 1.5]
        weights = [0.3, 0.3, 0.2, 0.15, 0.05]
        dur = random.choices(dur_choices, weights)[0]

        # Velocity variation for expression
        vel = random.randint(75, 100)

        # Rest sometimes
        if random.random() < 0.2:
            t += dur
            continue

        notes.append((start_time + t, pitch, dur, vel))
        t += dur

    return notes

# Generate lead parts - more active in later choruses
for chorus in range(4):
    chorus_start = chorus * 48  # 12 bars * 4 beats

    for bar_idx, root in enumerate(blues_bars):
        bar_start = chorus_start + bar_idx * 4

        # More licks as the song progresses
        activity = 0.3 + chorus * 0.2
        if random.random() < activity:
            lick_notes = generate_blues_lick(root, bar_start, 1)
            for t, pitch, dur, vel in lick_notes:
                add_note(LEAD, 0, pitch, t, dur, vel)

# Add some signature blues bends and fills
# Opening lick
opening_lick = [
    (0, key + 24 + 3, 0.5, 90),   # Blue note
    (0.5, key + 24 + 5, 0.25, 85),
    (0.75, key + 24 + 6, 0.25, 80),  # The classic b5
    (1.0, key + 24 + 7, 1.5, 95),
]
for t, p, d, v in opening_lick:
    add_note(LEAD, 0, p, t, d, v)

# Turnaround lick at end of each chorus
for chorus in range(4):
    turnaround_start = chorus * 48 + 44  # Last bar
    turnaround = [
        (0, key + 24 + 7, 0.5, 85),
        (0.5, key + 24 + 6, 0.5, 80),
        (1.0, key + 24 + 5, 0.5, 75),
        (1.5, key + 24 + 3, 0.5, 80),
        (2.0, key + 24, 0.75, 90),
        (2.75, key + 12 + 10, 0.25, 75),
        (3.0, key + 12 + 7, 1.0, 85),
    ]
    for t, p, d, v in turnaround:
        add_note(LEAD, 0, p, turnaround_start + t, d, v)

# === RHYTHM PIANO - Blues comping ===
for chorus in range(4):
    chorus_start = chorus * 48

    for bar_idx, root in enumerate(blues_bars):
        bar_start = chorus_start + bar_idx * 4

        # Blues piano voicing (root, 3, 7, 10 - or 3rd and 7th in left hand)
        chord_notes = [root - 12, root - 12 + 4, root - 12 + 10]  # Root, 3rd, 7th

        # Typical blues piano rhythm
        for beat in range(4):
            t = bar_start + beat

            # Swing feel - emphasize off-beats
            if beat % 2 == 0:
                vel = 70
                for note in chord_notes:
                    add_note(RHYTHM, 1, note, t, 0.4, vel)
            else:
                vel = 80
                for note in chord_notes:
                    add_note(RHYTHM, 1, note, t + 0.15, 0.35, vel)  # Slight swing

# === BASS - Walking blues bass ===
def walking_bass_line(root, bar_start):
    """Generate walking bass for one bar"""
    patterns = [
        # Pattern 1: Root, 3rd, 5th, approach
        [0, 4, 7, 6],
        # Pattern 2: Root, 5th, 3rd, 7th
        [0, 7, 4, 10],
        # Pattern 3: Chromatic approach
        [0, 3, 5, 6],
        # Pattern 4: Root-heavy
        [0, 0, 7, 10],
        # Pattern 5: Walking down
        [0, 10, 7, 5],
    ]

    pattern = random.choice(patterns)
    bass_root = root - 24  # Two octaves down

    notes = []
    for i, interval in enumerate(pattern):
        notes.append((bar_start + i, bass_root + interval, 0.9, 85))

    return notes

for chorus in range(4):
    chorus_start = chorus * 48

    for bar_idx, root in enumerate(blues_bars):
        bar_start = chorus_start + bar_idx * 4
        bass_notes = walking_bass_line(root, bar_start)
        for t, p, d, v in bass_notes:
            add_note(BASS, 2, p, t, d, v)

# === DRUMS - Shuffle beat ===
for bar in range(48):  # 4 choruses * 12 bars
    bar_start = bar * 4

    for beat in range(4):
        t = bar_start + beat

        # Kick: 1 and 3
        if beat in [0, 2]:
            add_note(DRUMS, 9, 36, t, 0.3, 90)

        # Snare: 2 and 4 with ghost notes
        if beat in [1, 3]:
            add_note(DRUMS, 9, 38, t, 0.3, 95)
        else:
            # Ghost notes
            if random.random() < 0.3:
                add_note(DRUMS, 9, 38, t + 0.5, 0.15, 40)

        # Shuffle hi-hat (triplet feel approximation)
        add_note(DRUMS, 9, 42, t, 0.2, 70)
        add_note(DRUMS, 9, 42, t + 0.66, 0.15, 50)  # Swing

    # Occasional ride bell
    if bar % 4 == 0:
        add_note(DRUMS, 9, 53, bar_start, 0.5, 65)

# === ORGAN - Sustained pads ===
for chorus in range(4):
    chorus_start = chorus * 48

    for bar_idx, root in enumerate(blues_bars):
        bar_start = chorus_start + bar_idx * 4

        # Hammond organ voicing - 3rd, 7th, 9th
        organ_notes = [root + 4, root + 10, root + 14]

        # Whole note pads with slight swell
        for note in organ_notes:
            add_note(ORGAN, 4, note, bar_start, 3.8, 50)

# === ENDING - Classic blues ending ===
end_time = 192  # After 4 choruses

# Final I chord with ritardando feel
final_chord = [key - 12, key, key + 4, key + 7, key + 10, key + 12]
for i, note in enumerate(final_chord):
    add_note(RHYTHM, 1, note, end_time + i * 0.1, 3.0, 80 - i * 5)

# Final bass note
add_note(BASS, 2, key - 24, end_time, 4.0, 90)

# Cymbal wash
add_note(DRUMS, 9, 49, end_time, 1.0, 80)

# Final lead note with "cry"
add_note(LEAD, 0, key + 24 + 3, end_time, 2.0, 95)  # Blue 3rd
add_note(LEAD, 0, key + 24, end_time + 2.5, 2.0, 85)  # Resolve to root

# Write file
with open("C:/Users/pc/Desktop/claude_hq/blues_track.mid", "wb") as f:
    midi.writeFile(f)

print("=" * 50)
print("BLUES TRACK COMPLETE")
print("=" * 50)
print("Title: Midnight Highway")
print("Style: Classic 12-Bar Blues")
print("Tempo: 72 BPM (slow blues)")
print("Key: E major/blues")
print("Duration: ~4 choruses (~2:40)")
print()
print("Features:")
print("  - Authentic 12-bar blues progression")
print("  - Walking bass line")
print("  - Shuffle drum pattern")
print("  - Blues scale lead guitar licks")
print("  - Hammond organ pads")
print("  - Classic turnarounds")
print()
print("Influences: BB King, Muddy Waters, Stevie Ray Vaughan")
print("=" * 50)
