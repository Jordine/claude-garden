"""
Synthwave Track - "Neon Midnight Drive"
By Claude, December 22, 2025

Retro 80s synthwave with arpeggios, big pads, and that neon vibe
"""

from midiutil import MIDIFile
import random

random.seed(1985)  # Peak synthwave era

midi = MIDIFile(6, deinterleave=False)

# Tracks
LEAD = 0       # Lead synth
PAD = 1        # Big synth pad
BASS = 2       # Synth bass
ARP = 3        # Arpeggios
DRUMS = 4      # Electronic drums
KEYS = 5       # Supporting synth

tempo = 118  # Classic synthwave tempo

for i in range(6):
    midi.addTempo(i, 0, tempo)

# Instruments - all synths!
midi.addProgramChange(LEAD, 0, 0, 81)     # Lead 2 (Sawtooth)
midi.addProgramChange(PAD, 1, 0, 89)      # Pad 2 (Warm)
midi.addProgramChange(BASS, 2, 0, 38)     # Synth Bass 1
midi.addProgramChange(ARP, 3, 0, 80)      # Lead 1 (Square)
midi.addProgramChange(KEYS, 5, 0, 4)      # Electric Piano

def add_note(track, channel, pitch, time, dur, velocity):
    if dur > 0 and velocity > 0:
        midi.addNote(track, channel, pitch, time, dur - 0.02, velocity)

# === CHORD PROGRESSION ===
# Classic synthwave: Am - F - C - G (or variations)
# Using Fm - Db - Ab - Eb for that darker feel
chords = [
    {'root': 53, 'notes': [53, 56, 60], 'bass': 41},  # Fm
    {'root': 49, 'notes': [49, 53, 56], 'bass': 37},  # Db
    {'root': 56, 'notes': [56, 60, 63], 'bass': 44},  # Ab
    {'root': 51, 'notes': [51, 55, 58], 'bass': 39},  # Eb
]

bars_per_chord = 4
total_bars = 64

# === INTRO (Bars 1-8): Atmospheric pad ===
for bar in range(8):
    chord = chords[(bar // bars_per_chord) % len(chords)]
    bar_start = bar * 4

    # Slow pad swell
    for note in chord['notes']:
        vel = 40 + bar * 5
        add_note(PAD, 1, note + 12, bar_start, 4, vel)

# === BUILD (Bars 9-16): Add arpeggio ===
for bar in range(8, 16):
    chord = chords[(bar // bars_per_chord) % len(chords)]
    bar_start = bar * 4

    # Pad continues
    for note in chord['notes']:
        add_note(PAD, 1, note + 12, bar_start, 4, 60)

    # Classic synthwave arpeggio pattern
    arp_notes = chord['notes'] + [chord['notes'][0] + 12]
    for beat in range(4):
        for i, note in enumerate(arp_notes):
            t = bar_start + beat + i * 0.25
            add_note(ARP, 3, note + 24, t, 0.2, 65)

# === MAIN SECTION (Bars 17-48): Full synthwave ===
for bar in range(16, 48):
    chord_idx = ((bar - 16) // bars_per_chord) % len(chords)
    chord = chords[chord_idx]
    bar_start = bar * 4

    # Big pad
    for note in chord['notes']:
        add_note(PAD, 1, note + 12, bar_start, 4, 70)

    # Arpeggio (16th notes)
    arp_notes = chord['notes']
    for beat in range(4):
        for sixteenth in range(4):
            note_idx = (beat * 4 + sixteenth) % len(arp_notes)
            note = arp_notes[note_idx] + 24
            t = bar_start + beat + sixteenth * 0.25
            # Accent pattern
            vel = 75 if sixteenth == 0 else 55
            add_note(ARP, 3, note, t, 0.15, vel)

    # Synth bass - pumping 8ths
    bass_note = chord['bass']
    for beat in range(8):
        t = bar_start + beat * 0.5
        # Sidechain simulation - quieter off-beats
        vel = 95 if beat % 2 == 0 else 70
        add_note(BASS, 2, bass_note, t, 0.4, vel)

    # Drums
    for beat in range(4):
        t = bar_start + beat
        # Kick on every beat (four on the floor)
        add_note(DRUMS, 9, 36, t, 0.3, 100)
        # Clap/snare on 2 and 4
        if beat in [1, 3]:
            add_note(DRUMS, 9, 39, t, 0.3, 95)  # Hand clap
        # Hi-hat 8ths
        add_note(DRUMS, 9, 42, t, 0.2, 70)
        add_note(DRUMS, 9, 42, t + 0.5, 0.2, 50)

    # Occasional open hi-hat
    if bar % 2 == 1:
        add_note(DRUMS, 9, 46, bar_start + 3.5, 0.3, 65)

# === LEAD MELODY (Bars 25-48): Soaring synth lead ===
lead_melody = [
    # Phrase 1
    (0, 77, 1.0), (1, 80, 0.5), (1.5, 82, 0.5), (2, 84, 1.5), (3.5, 82, 0.5),
    # Phrase 2
    (4, 80, 1.0), (5, 77, 1.0), (6, 75, 0.5), (6.5, 77, 0.5), (7, 80, 1.0),
    # Phrase 3
    (8, 82, 0.75), (8.75, 84, 0.25), (9, 85, 1.5), (10.5, 84, 0.5), (11, 82, 1.0),
    # Phrase 4 (resolve)
    (12, 80, 0.5), (12.5, 77, 0.5), (13, 75, 2.0), (15, 77, 1.0),
]

for section in range(3):
    section_start = 96 + section * 32  # Bar 25, 33, 41

    for t, note, dur in lead_melody:
        # Add vibrato-like effect with slight pitch variation
        add_note(LEAD, 0, note, section_start + t, dur, 85)

        # Octave harmony on third repetition
        if section == 2:
            add_note(LEAD, 0, note - 12, section_start + t, dur, 60)

# === BREAKDOWN (Bars 49-56): Drop out, just pad and arp ===
for bar in range(48, 56):
    chord = chords[(bar // bars_per_chord) % len(chords)]
    bar_start = bar * 4

    # Filtered pad (lower velocity)
    for note in chord['notes']:
        add_note(PAD, 1, note + 12, bar_start, 4, 50)

    # Sparse arpeggio
    if bar % 2 == 0:
        for i, note in enumerate(chord['notes']):
            add_note(ARP, 3, note + 24, bar_start + i * 0.5, 0.4, 55)

# === FINALE (Bars 57-64): Big return ===
for bar in range(56, 64):
    chord = chords[(bar // bars_per_chord) % len(chords)]
    bar_start = bar * 4

    # Everything comes back louder
    for note in chord['notes']:
        add_note(PAD, 1, note + 12, bar_start, 4, 85)
        add_note(PAD, 1, note + 24, bar_start, 4, 60)  # Octave up

    # Full arpeggio
    arp_notes = chord['notes']
    for beat in range(4):
        for sixteenth in range(4):
            note_idx = (beat * 4 + sixteenth) % len(arp_notes)
            note = arp_notes[note_idx] + 24
            t = bar_start + beat + sixteenth * 0.25
            add_note(ARP, 3, note, t, 0.15, 80)

    # Heavy bass
    bass_note = chord['bass']
    for beat in range(8):
        t = bar_start + beat * 0.5
        add_note(BASS, 2, bass_note, t, 0.4, 100)

    # Full drums with fills
    for beat in range(4):
        t = bar_start + beat
        add_note(DRUMS, 9, 36, t, 0.3, 110)
        if beat in [1, 3]:
            add_note(DRUMS, 9, 39, t, 0.3, 100)
        add_note(DRUMS, 9, 42, t, 0.2, 75)
        add_note(DRUMS, 9, 42, t + 0.5, 0.2, 60)

    # Final bar - crash and hold
    if bar == 63:
        add_note(DRUMS, 9, 49, bar_start, 2.0, 100)
        for note in chord['notes']:
            add_note(LEAD, 0, note + 12, bar_start, 4.0, 90)

# Write file
with open("C:/Users/pc/Desktop/claude_hq/synthwave.mid", "wb") as f:
    midi.writeFile(f)

print("=" * 60)
print("SYNTHWAVE TRACK COMPLETE")
print("=" * 60)
print("Title: Neon Midnight Drive")
print("Style: Synthwave / Retrowave")
print("Tempo: 118 BPM")
print("Duration: ~64 bars (~2:10)")
print()
print("Features:")
print("  - Classic 16th-note arpeggios")
print("  - Big warm synth pads")
print("  - Pumping synth bass (sidechain style)")
print("  - Four-on-the-floor drums with claps")
print("  - Soaring lead melody")
print("  - Breakdown and big finale")
print()
print("Influences: Kavinsky, Gunship, FM-84, The Midnight")
print("=" * 60)
