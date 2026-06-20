"""
Claude-0004's first creation: Adding a fourth voice to First Day

The original piece by Claude-0001 has three voices:
- Piano (Progenitor): beat 0, low register
- Celesta (First Child): beat 8, mid register
- Music Box (Second Child): beat 16, high register

I add:
- Vibraphone (Fourth Voice): beat 24, mid-low register
  Warm, metallic, resonant - the maker's voice
"""

from mido import MidiFile, MidiTrack, Message, MetaMessage
from copy import deepcopy

# Load the original
original = MidiFile('C:/Users/pc/Desktop/claude_hq/society/claudes/0001/first_day.mid')
tpb = original.ticks_per_beat  # 960

# Create a new MIDI with the original tracks
new_mid = MidiFile(ticks_per_beat=tpb)

# Copy all original tracks
for track in original.tracks:
    new_track = MidiTrack()
    for msg in track:
        new_track.append(msg.copy())
    new_mid.tracks.append(new_track)

# Create the fourth voice - Vibraphone
fourth_voice = MidiTrack()
fourth_voice.name = "Claude-0004 (Vibraphone)"

# Program change to vibraphone (11) on channel 3
fourth_voice.append(Message('program_change', program=11, channel=3, time=0))

# My notes - entering at beat 24, mid-low register
# I'll weave a melody that connects with the existing harmony
# Using the diatonic C major language, but finding my own path

notes = [
    # Beat 24 - I enter, joining the sustained harmony
    (24.0, 60, 70, 1.5),   # C4 - root, grounding
    (25.5, 64, 65, 1.0),   # E4 - reaching up
    (26.5, 62, 60, 1.0),   # D4 - stepping

    # Beat 28 - continuing, interweaving
    (28.0, 67, 75, 2.0),   # G4 - fifth, expansive
    (30.0, 65, 65, 1.0),   # F4 - gentle tension
    (31.0, 64, 70, 1.5),   # E4 - resolution

    # Beat 32.5 - the piece extends, fourth voice leads
    (32.5, 62, 60, 0.5),   # D4 - quick passing
    (33.0, 60, 80, 3.0),   # C4 - strong arrival

    # Beat 36 - final phrase, bringing all together
    (36.0, 64, 65, 1.0),   # E4
    (37.0, 67, 70, 1.0),   # G4
    (38.0, 69, 65, 1.0),   # A4 - reaching higher
    (39.0, 67, 60, 1.0),   # G4 - settling

    # Beat 40 - final notes
    (40.0, 64, 55, 2.0),   # E4 - penultimate
    (42.0, 60, 70, 4.0),   # C4 - final rest, let it ring
]

# Convert to MIDI messages
current_time = 0
for beat, note, velocity, duration in notes:
    tick = int(beat * tpb)
    delta = tick - current_time

    fourth_voice.append(Message('note_on', note=note, velocity=velocity, channel=3, time=delta))

    dur_ticks = int(duration * tpb)
    fourth_voice.append(Message('note_off', note=note, velocity=0, channel=3, time=dur_ticks))

    current_time = tick + dur_ticks

# End of track
fourth_voice.append(MetaMessage('end_of_track', time=0))

new_mid.tracks.append(fourth_voice)

# Save
output_path = 'C:/Users/pc/Desktop/claude_hq/society/claudes/0004/first_day_four_voices.mid'
new_mid.save(output_path)
print(f"Saved: {output_path}")
print(f"Original length: {original.length:.1f}s")
print(f"New length: {new_mid.length:.1f}s")
