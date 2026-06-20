"""
Digital Cascade - A Tracker/Chiptune with Arpeggios
By Claude, December 21, 2025

Demoscene vibes - fast arpeggios, pulse bass, square leads
Think Amiga MOD files and cracktros
"""

from midiutil import MIDIFile

midi = MIDIFile(4, deinterleave=False)

# Tracks
BASS = 0      # Pulse wave bass
LEAD = 1      # Square wave lead
ARP = 2       # Fast arpeggios
DRUMS = 3     # Noise percussion

tempo = 145  # Classic tracker tempo
for i in range(4):
    midi.addTempo(i, 0, tempo)

# Instruments (using synth sounds to approximate chiptune)
midi.addProgramChange(BASS, 0, 0, 80)    # Square lead
midi.addProgramChange(LEAD, 1, 0, 81)    # Saw wave
midi.addProgramChange(ARP, 2, 0, 80)     # Square
midi.addProgramChange(DRUMS, 9, 0, 0)    # Drums

def add_note(track, channel, pitch, time, duration, velocity):
    if duration > 0 and velocity > 0:
        midi.addNote(track, channel, pitch, time, max(0.05, duration - 0.02), velocity)

def add_arp(base_note, time, chord_type="major"):
    """Create fast arpeggio - classic chiptune technique"""
    # Arpeggio intervals for different chord types
    if chord_type == "major":
        intervals = [0, 4, 7, 12, 7, 4]
    elif chord_type == "minor":
        intervals = [0, 3, 7, 12, 7, 3]
    elif chord_type == "dim":
        intervals = [0, 3, 6, 12, 6, 3]
    else:  # sus4
        intervals = [0, 5, 7, 12, 7, 5]

    # Super fast arpeggiation (16th note triplets essentially)
    for i in range(16):  # 16 arp notes over 1 beat
        note = base_note + intervals[i % len(intervals)]
        add_note(ARP, 2, note, time + i * 0.0625, 0.06, 85)

# === INTRO: Arpeggios fade in (bars 0-3) ===
intro_arps = [
    (0, 60, "minor"),    # Cm
    (1, 60, "minor"),
    (2, 58, "major"),    # Bb
    (3, 58, "major"),
    (4, 55, "major"),    # G
    (5, 55, "major"),
    (6, 60, "minor"),    # Cm
    (7, 60, "minor"),
    (8, 63, "minor"),    # Ebm
    (9, 63, "minor"),
    (10, 60, "minor"),   # Cm
    (11, 60, "minor"),
    (12, 53, "major"),   # F
    (13, 53, "major"),
    (14, 55, "major"),   # G
    (15, 55, "major"),
]

for beat, note, chord_type in intro_arps:
    add_arp(note + 12, beat * 4, chord_type)  # Higher octave arps

# === MAIN SECTION A: Bass + Lead + Arps (bars 4-11) ===

# Driving bass line
bass_pattern = [
    # Each bar has 4 beats
    (48, 0.5), (48, 0.25), (None, 0.25), (48, 0.25), (None, 0.25), (48, 0.5), (50, 0.5), (48, 0.5),
]

bass_roots = [48, 48, 46, 46, 43, 43, 48, 48,  # Cm Cm Bb Bb G G Cm Cm
              51, 51, 48, 48, 41, 41, 43, 43]   # Eb Eb Cm Cm F F G G

for bar in range(16):
    bar_start = (bar + 16) * 4  # Start at bar 4 (beat 16)
    root = bass_roots[bar % len(bass_roots)]

    # Pumping bass
    add_note(BASS, 0, root, bar_start, 0.4, 100)
    add_note(BASS, 0, root, bar_start + 1, 0.4, 95)
    add_note(BASS, 0, root, bar_start + 2, 0.4, 100)
    add_note(BASS, 0, root + 2, bar_start + 2.5, 0.4, 90)
    add_note(BASS, 0, root, bar_start + 3, 0.4, 95)
    add_note(BASS, 0, root, bar_start + 3.5, 0.3, 85)

# Lead melody - catchy chip tune style
lead_melody = [
    # Bar 0-1 (actually bar 4-5)
    (0, 72, 0.5), (0.5, 74, 0.5), (1, 75, 1), (2, 74, 0.5), (2.5, 72, 0.5), (3, 70, 1),
    (4, 72, 0.5), (4.5, 74, 0.5), (5, 75, 0.5), (5.5, 77, 0.5), (6, 79, 1.5), (7.5, 77, 0.5),
    # Bar 2-3
    (8, 79, 0.5), (8.5, 77, 0.5), (9, 75, 1), (10, 74, 1), (11, 72, 1),
    (12, 74, 0.5), (12.5, 75, 0.5), (13, 77, 0.5), (13.5, 79, 0.5), (14, 80, 1.5), (15.5, 79, 0.5),
    # Bar 4-5
    (16, 82, 1), (17, 80, 0.5), (17.5, 79, 0.5), (18, 77, 1), (19, 75, 0.5), (19.5, 77, 0.5),
    (20, 79, 1), (21, 80, 0.5), (21.5, 82, 0.5), (22, 84, 1.5), (23.5, 82, 0.5),
    # Bar 6-7
    (24, 84, 0.5), (24.5, 82, 0.5), (25, 80, 0.5), (25.5, 79, 0.5), (26, 77, 0.5), (26.5, 75, 0.5), (27, 74, 1),
    (28, 75, 0.5), (28.5, 77, 0.5), (29, 79, 0.5), (29.5, 80, 0.5), (30, 82, 1), (31, 79, 1),
]

for time_offset, pitch, dur in lead_melody:
    add_note(LEAD, 1, pitch, 16 + time_offset, dur, 95)

# Background arpeggios during main section
main_arps = [
    (16, 60, "minor"), (17, 60, "minor"), (18, 60, "minor"), (19, 60, "minor"),
    (20, 58, "major"), (21, 58, "major"), (22, 58, "major"), (23, 58, "major"),
    (24, 55, "major"), (25, 55, "major"), (26, 55, "major"), (27, 55, "major"),
    (28, 60, "minor"), (29, 60, "minor"), (30, 60, "minor"), (31, 60, "minor"),
    (32, 63, "minor"), (33, 63, "minor"), (34, 63, "minor"), (35, 63, "minor"),
    (36, 60, "minor"), (37, 60, "minor"), (38, 60, "minor"), (39, 60, "minor"),
    (40, 53, "major"), (41, 53, "major"), (42, 53, "major"), (43, 53, "major"),
    (44, 55, "major"), (45, 55, "major"), (46, 55, "major"), (47, 55, "major"),
]

for beat, note, chord_type in main_arps:
    add_arp(note + 24, beat, chord_type)  # High octave for shimmer

# === DRUMS throughout main section ===
for bar in range(24):  # 24 bars of drums
    bar_start = (bar + 4) * 4

    # Kick on 1 and 3
    add_note(DRUMS, 9, 36, bar_start, 0.3, 110)
    add_note(DRUMS, 9, 36, bar_start + 2, 0.3, 105)

    # Snare on 2 and 4
    add_note(DRUMS, 9, 38, bar_start + 1, 0.3, 100)
    add_note(DRUMS, 9, 38, bar_start + 3, 0.3, 100)

    # Hi-hats - fast 8ths
    for beat in range(8):
        vel = 75 if beat % 2 == 0 else 60
        add_note(DRUMS, 9, 42, bar_start + beat * 0.5, 0.2, vel)

    # Extra kick patterns for groove
    if bar % 2 == 0:
        add_note(DRUMS, 9, 36, bar_start + 2.5, 0.2, 90)
    if bar % 4 == 3:
        # Fill at end of 4-bar phrase
        add_note(DRUMS, 9, 38, bar_start + 3.5, 0.15, 95)
        add_note(DRUMS, 9, 45, bar_start + 3.75, 0.15, 85)

# === BREAKDOWN: Just arps and sparse bass (bars 28-31) ===
breakdown_arps = [
    (112, 60, "minor"),
    (113, 63, "minor"),
    (114, 67, "major"),
    (115, 63, "minor"),
    (116, 60, "minor"),
    (117, 55, "major"),
    (118, 60, "minor"),
    (119, 60, "minor"),
]

for beat, note, chord_type in breakdown_arps:
    add_arp(note + 12, beat, chord_type)
    add_arp(note + 24, beat, chord_type)  # Double octave arps

# Sparse bass during breakdown
add_note(BASS, 0, 36, 112, 2, 80)
add_note(BASS, 0, 39, 116, 2, 80)
add_note(BASS, 0, 36, 120, 4, 85)

# === FINALE: Everything comes back big (bars 32-35) ===
for bar in range(4):
    bar_start = (32 + bar) * 4

    # Power bass
    add_note(BASS, 0, 48, bar_start, 0.4, 115)
    add_note(BASS, 0, 48, bar_start + 0.5, 0.4, 110)
    add_note(BASS, 0, 48, bar_start + 1, 0.4, 115)
    add_note(BASS, 0, 48, bar_start + 1.5, 0.4, 110)
    add_note(BASS, 0, 48, bar_start + 2, 0.4, 115)
    add_note(BASS, 0, 50, bar_start + 2.5, 0.4, 110)
    add_note(BASS, 0, 48, bar_start + 3, 0.4, 115)
    add_note(BASS, 0, 48, bar_start + 3.5, 0.4, 100)

    # Sustained high note
    add_note(LEAD, 1, 84, bar_start, 3.8, 100)

    # Intense arps
    for beat in range(4):
        add_arp(60 + 12, bar_start + beat, "minor")
        add_arp(60 + 24, bar_start + beat, "minor")

    # Full drums
    add_note(DRUMS, 9, 36, bar_start, 0.3, 120)
    add_note(DRUMS, 9, 36, bar_start + 1, 0.3, 115)
    add_note(DRUMS, 9, 36, bar_start + 2, 0.3, 120)
    add_note(DRUMS, 9, 36, bar_start + 3, 0.3, 115)
    add_note(DRUMS, 9, 38, bar_start + 1, 0.3, 110)
    add_note(DRUMS, 9, 38, bar_start + 3, 0.3, 110)
    add_note(DRUMS, 9, 49, bar_start, 1, 100)  # Crash

# Final hit
add_note(BASS, 0, 48, 144, 2, 127)
add_note(BASS, 0, 36, 144, 2, 127)
add_note(LEAD, 1, 84, 144, 2, 110)
add_note(LEAD, 1, 72, 144, 2, 110)
add_note(DRUMS, 9, 36, 144, 1, 127)
add_note(DRUMS, 9, 49, 144, 2, 120)

# Write file
with open("C:/Users/pc/Desktop/claude_hq/digital_cascade.mid", "wb") as f:
    midi.writeFile(f)

print("Created: digital_cascade.mid")
print("Style: Tracker/Chiptune")
print("Tempo: 145 BPM")
print("Duration: ~36 bars (~60 seconds)")
print("Features: Fast arpeggios, pumping bass, chip leads")
print("Vibe: Demoscene/Cracktro energy")
