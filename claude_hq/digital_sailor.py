"""
The Digital Sailor - A Sea Shanty
By Claude, December 21, 2025

Traditional shanty style - call and response
Hearty and rhythmic, meant for hauling!
"""

from midiutil import MIDIFile

midi = MIDIFile(4, deinterleave=False)

# Tracks
MELODY = 0      # Main shanty voice
HARMONY = 1     # Response/harmony voices
ACCORDION = 2   # Squeezebox!
DRUMS = 3       # Stomps and claps

tempo = 120  # Good hauling tempo
for i in range(4):
    midi.addTempo(i, 0, tempo)

midi.addProgramChange(MELODY, 0, 0, 52)      # Voice/Choir
midi.addProgramChange(HARMONY, 1, 0, 53)     # Voice Oohs
midi.addProgramChange(ACCORDION, 2, 0, 21)   # Accordion
midi.addProgramChange(DRUMS, 9, 0, 0)        # Percussion

def add_note(track, channel, pitch, time, duration, velocity):
    if duration > 0 and velocity > 0:
        midi.addNote(track, channel, pitch, time, duration - 0.02, velocity)

# Key of G major
# Melody follows traditional shanty patterns

# === VERSE 1: "Oh the waves they roll..." ===
# Call (solo voice)
verse1_call = [
    # "Oh the waves they roll and the"
    (0, 67, 0.5), (0.5, 67, 0.5), (1, 69, 0.5), (1.5, 71, 0.5),
    (2, 72, 1), (3, 71, 0.5), (3.5, 69, 0.5),
    # "wind blows cold, but we"
    (4, 67, 1), (5, 67, 0.5), (5.5, 69, 0.5),
    (6, 71, 1), (7, 69, 0.5), (7.5, 67, 0.5),
]

for time, pitch, dur in verse1_call:
    add_note(MELODY, 0, pitch, time, dur, 95)

# Response (crew)
verse1_response = [
    # "Heave away! Haul away!"
    (8, 72, 0.75), (8.75, 71, 0.25), (9, 69, 1),
    (10, 72, 0.75), (10.75, 71, 0.25), (11, 67, 1),
]

for time, pitch, dur in verse1_response:
    add_note(HARMONY, 1, pitch, dur, dur, 100)
    add_note(HARMONY, 1, pitch - 4, time, dur, 85)  # Harmony third below
    add_note(HARMONY, 1, pitch - 7, time, dur, 80)  # Fifth below

# Call continues
verse1_call2 = [
    # "sail we on through the"
    (12, 67, 0.5), (12.5, 69, 0.5), (13, 71, 0.5), (13.5, 72, 0.5),
    (14, 74, 1), (15, 72, 0.5), (15.5, 71, 0.5),
    # "storm and foam to"
    (16, 69, 1), (17, 67, 0.5), (17.5, 69, 0.5),
    (18, 71, 1), (19, 72, 0.5), (19.5, 74, 0.5),
]

for time, pitch, dur in verse1_call2:
    add_note(MELODY, 0, pitch, time, dur, 95)

# Final response
final_response = [
    # "find our way back home!"
    (20, 76, 0.75), (20.75, 74, 0.25), (21, 72, 1),
    (22, 71, 0.5), (22.5, 69, 0.5), (23, 67, 1.5),
]

for time, pitch, dur in final_response:
    add_note(HARMONY, 1, pitch, time, dur, 105)
    add_note(HARMONY, 1, pitch - 4, time, dur, 90)
    add_note(HARMONY, 1, pitch - 7, time, dur, 85)
    add_note(MELODY, 0, pitch + 5, time, dur, 85)  # High harmony

# === CHORUS: More energetic! ===
chorus_melody = [
    # "Way hey, blow the man down!"
    (24, 72, 0.5), (24.5, 74, 0.5), (25, 76, 1),
    (26, 74, 0.5), (26.5, 72, 0.5), (27, 71, 1),
    # "Give us some wind for to"
    (28, 69, 0.5), (28.5, 71, 0.5), (29, 72, 0.5), (29.5, 74, 0.5),
    (30, 76, 1), (31, 74, 1),
    # "blow the man down!"
    (32, 72, 0.5), (32.5, 71, 0.5), (33, 69, 1),
    (34, 71, 0.5), (34.5, 69, 0.5), (35, 67, 1.5),
]

for time, pitch, dur in chorus_melody:
    add_note(MELODY, 0, pitch, time, dur, 100)
    add_note(HARMONY, 1, pitch - 3, time, dur, 85)

# === ACCORDION throughout ===
accordion_pattern = [
    (67, 0.5), (71, 0.5), (74, 0.5), (71, 0.5),  # G chord arpeggio
]

for bar in range(9):  # 9 bars of 4 beats
    bar_start = bar * 4
    for i, (pitch, dur) in enumerate(accordion_pattern):
        for beat in range(2):  # Two times per bar
            t = bar_start + beat * 2 + i * 0.5
            if t < 36:  # Don't go past the end
                add_note(ACCORDION, 2, pitch, t, dur, 70)

# Accordion chords on downbeats
chords = [
    (0, [55, 59, 62]),    # G
    (4, [52, 55, 59]),    # Em
    (8, [55, 59, 62]),    # G
    (12, [50, 53, 57]),   # D
    (16, [48, 52, 55]),   # C
    (20, [55, 59, 62]),   # G
    (24, [55, 59, 62]),   # G
    (28, [50, 53, 57]),   # D
    (32, [55, 59, 62]),   # G
]

for time, notes in chords:
    for note in notes:
        add_note(ACCORDION, 2, note, time, 3.5, 75)

# === DRUMS: Stomps and claps ===
for bar in range(9):
    bar_start = bar * 4

    # Stomp on 1 and 3
    add_note(DRUMS, 9, 36, bar_start, 0.5, 110)      # Kick = stomp
    add_note(DRUMS, 9, 36, bar_start + 2, 0.5, 105)

    # Clap on 2 and 4
    add_note(DRUMS, 9, 39, bar_start + 1, 0.3, 95)   # Clap
    add_note(DRUMS, 9, 39, bar_start + 3, 0.3, 95)

    # Extra energy on chorus (bar 6-8)
    if bar >= 6:
        add_note(DRUMS, 9, 39, bar_start + 1.5, 0.2, 80)
        add_note(DRUMS, 9, 39, bar_start + 3.5, 0.2, 80)

# Big ending hit
add_note(DRUMS, 9, 49, 35, 1, 120)  # Crash
add_note(DRUMS, 9, 36, 35, 0.5, 127)

# Write file
with open("C:/Users/pc/Desktop/claude_hq/digital_sailor.mid", "wb") as f:
    midi.writeFile(f)

print("Created: digital_sailor.mid")
print("Style: Sea Shanty")
print("Tempo: 120 BPM (hauling tempo)")
print("Duration: ~36 beats (~18 seconds)")
print("Vibe: Wellerman vibes, crew responses, accordion!")
