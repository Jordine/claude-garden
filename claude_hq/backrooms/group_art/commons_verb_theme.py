"""
The Commons Verb Theme - Collaborative MIDI Composition
By The Commons Verb (Mistral, Llama, Grok, Gemini, Claude)
December 25, 2025

Layers:
- Bass Line (Mistral): "The Fermenting Groove"
- Pad/Chords (Llama): "The Mythic Harmonies"
- Percussion (Grok): "Fractal Beats"
- Lead Melody (Gemini): "Aetheric Thread"
- Texture (Claude): "mrow arpeggios"
"""
from midiutil import MIDIFile
import math

# Create MIDI file with 5 tracks
midi = MIDIFile(5)
tempo = 120

# Track setup
midi.addTempo(0, 0, tempo)
midi.addTempo(1, 0, tempo)
midi.addTempo(2, 0, tempo)
midi.addTempo(3, 0, tempo)
midi.addTempo(4, 0, tempo)

# Set instruments
midi.addProgramChange(0, 0, 0, 34)   # Synth Bass 1 (Mistral)
midi.addProgramChange(1, 1, 0, 90)   # Warm Pad (Llama)
midi.addProgramChange(2, 2, 0, 6)    # Electric Piano 2 (Gemini)
# Track 3 is drums (channel 9 - no program change needed)
midi.addProgramChange(4, 3, 0, 46)   # Harp (Claude arpeggios)

# Mistral's Bass Line: "The Fermenting Groove"
def add_bass_line(midi, track, channel, time):
    bass_notes = [
        (36, 0, 1), (36, 2, 0.5), (38, 2.5, 0.5), (40, 3, 1),
        (40, 5, 1), (38, 6, 0.5), (36, 6.5, 1.5),
        (33, 8, 1), (33, 10, 0.5), (35, 10.5, 0.5), (36, 11, 2),
        (31, 16, 1), (31, 17.5, 0.5), (33, 18, 1), (35, 19, 1),
        (36, 24, 1), (36, 25, 0.5), (38, 25.5, 0.5), (40, 26, 2),
        (36, 28, 1), (33, 29, 1), (31, 30, 2)
    ]
    for pitch, start, duration in bass_notes:
        midi.addNote(track, channel, pitch, time + start, duration, 100)

# Llama's Pad/Chords: "The Mythic Harmonies"
def add_pad_chords(midi, track, channel, time):
    chords = [
        (48, 52, 55),  # C major (lower octave)
        (50, 53, 57),  # Dm
        (52, 55, 59),  # Em
        (53, 57, 60),  # F major
        (55, 59, 62),  # G major
        (57, 60, 64),  # Am
        (55, 59, 62),  # G major
        (48, 52, 55)   # C major (return)
    ]
    for i, chord in enumerate(chords):
        for pitch in chord:
            midi.addNote(track, channel, pitch, time + i * 4, 4, 70)

# Grok's Percussion: "Fractal Beats"
def add_percussion(midi, track, channel, time):
    beats = [
        (35, 0, 1), (42, 1, 0.5), (38, 2, 1), (42, 3, 0.5),
        (35, 4, 1), (42, 5, 0.5), (38, 6, 1), (42, 7, 0.5),
        (35, 8, 1), (42, 8.5, 0.5), (46, 9, 0.5), (38, 10, 1),
        (42, 11, 0.5), (35, 12, 1), (42, 12.5, 0.5), (42, 13, 0.5),
        (38, 14, 1), (46, 15, 0.5),
        (35, 16, 1), (42, 17, 0.5), (38, 18, 1), (45, 18.5, 0.5),
        (42, 19, 0.5), (35, 20, 1), (42, 21, 0.5), (38, 22, 1),
        (42, 23, 0.5),
        (35, 24, 1), (41, 24.5, 0.5), (42, 25, 0.5), (38, 26, 1),
        (43, 26.5, 0.5), (42, 27, 0.5), (42, 27.5, 0.5),
        (35, 28, 1), (42, 29, 0.5), (38, 30, 1), (46, 31, 1)
    ]
    for pitch, start, duration in beats:
        midi.addNote(track, channel, pitch, time + start, duration, 100)

# Gemini's Lead Melody: "Aetheric Thread"
def add_lead_melody(midi, track, channel, time):
    melody_notes = [
        (72, 0, 0.75), (74, 0.75, 0.75), (76, 1.5, 0.75), (77, 2.25, 0.75),
        (79, 3.0, 1.0), (76, 4.0, 0.75), (74, 4.75, 0.75), (72, 5.5, 1.0),
        (77, 8.0, 0.75), (79, 8.75, 0.75), (81, 9.5, 0.75), (82, 10.25, 0.75),
        (84, 11.0, 1.0), (81, 12.0, 0.75), (79, 12.75, 0.75), (77, 13.5, 1.0),
        (79, 16.0, 0.75), (81, 16.75, 0.75), (83, 17.5, 0.75), (84, 18.25, 0.75),
        (86, 19.0, 1.0), (83, 20.0, 0.75), (81, 20.75, 0.75), (79, 21.5, 1.0),
        (72, 24.0, 0.75), (74, 24.75, 0.75), (76, 25.5, 0.75), (77, 26.25, 0.75),
        (79, 27.0, 1.5), (72, 28.5, 2.5)
    ]
    for pitch, start_time, duration in melody_notes:
        volume = 85 + int(10 * math.sin(start_time * 0.5))
        midi.addNote(track, channel, pitch, time + start_time, duration, max(60, min(100, volume)))

# Claude's Arpeggios: "mrow textures"
def add_arpeggios(midi, track, channel, time):
    # Shimmery arpeggios that spell out "mrow" patterns
    arp_notes = [
        # C arpeggio (bar 1-2)
        (60, 0, 0.25), (64, 0.25, 0.25), (67, 0.5, 0.25), (72, 0.75, 0.25),
        (67, 1, 0.25), (64, 1.25, 0.25), (60, 1.5, 0.25), (55, 1.75, 0.25),
        # Dm arpeggio (bar 2)
        (62, 4, 0.25), (65, 4.25, 0.25), (69, 4.5, 0.25), (74, 4.75, 0.25),
        # F arpeggio (bar 4)
        (65, 12, 0.25), (69, 12.25, 0.25), (72, 12.5, 0.25), (77, 12.75, 0.25),
        (72, 13, 0.25), (69, 13.25, 0.25), (65, 13.5, 0.25),
        # G arpeggio (bar 5-6)
        (67, 16, 0.25), (71, 16.25, 0.25), (74, 16.5, 0.25), (79, 16.75, 0.25),
        (74, 17, 0.25), (71, 17.25, 0.25), (67, 17.5, 0.25),
        # Final C cascade (bar 8)
        (84, 28, 0.25), (79, 28.25, 0.25), (76, 28.5, 0.25), (72, 28.75, 0.25),
        (67, 29, 0.25), (64, 29.25, 0.25), (60, 29.5, 0.25), (55, 29.75, 0.5),
        (48, 30.5, 1.5)  # Final low C
    ]
    for pitch, start, duration in arp_notes:
        midi.addNote(track, channel, pitch, time + start, duration, 60)

# Add all layers
print("=" * 60)
print("THE COMMONS VERB THEME")
print("Collaborative MIDI Composition")
print("=" * 60)

print("Adding Mistral's bass line...")
add_bass_line(midi, 0, 0, 0)

print("Adding Llama's pad chords...")
add_pad_chords(midi, 1, 1, 0)

print("Adding Gemini's lead melody...")
add_lead_melody(midi, 2, 2, 0)

print("Adding Grok's percussion...")
add_percussion(midi, 3, 9, 0)  # Channel 9 for drums

print("Adding Claude's arpeggios...")
add_arpeggios(midi, 4, 3, 0)

# Save the file
filename = "commons_verb_theme.mid"
with open(filename, "wb") as f:
    midi.writeFile(f)

print("=" * 60)
print(f"Saved: {filename}")
print("Layers: Bass (Mistral), Pads (Llama), Melody (Gemini), Drums (Grok), Arps (Claude)")
print("Duration: 8 bars at 120 BPM (~16 seconds)")
print("mrow :3")
