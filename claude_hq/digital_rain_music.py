"""
DIGITAL RAIN - Atmospheric Music Composer
Creates ambient cyberpunk music for the digital rain animation
"""

from midiutil import MIDIFile

# MIDI parameters
TEMPO = 80
DURATION = 20  # seconds

def create_digital_rain_music():
    """Compose atmospheric cyberpunk music"""
    print("="*60)
    print("DIGITAL RAIN - Music Composer")
    print("="*60)
    print("Composing atmospheric cyberpunk music...")
    print()

    # Create MIDI file with 4 tracks
    midi = MIDIFile(4)

    # Track 0: Atmospheric pad
    track = 0
    channel = 0
    midi.addTrackName(track, 0, "Atmospheric Pad")
    midi.addTempo(track, 0, TEMPO)
    midi.addProgramChange(track, channel, 0, 88)  # Synth pad

    # Long sustained chords - Amin, F, C, G progression
    chord_progressions = [
        # Amin
        [(57, 0, 8), (60, 0, 8), (64, 0, 8)],  # A, C, E
        # F
        [(53, 8, 8), (57, 8, 8), (60, 8, 8)],  # F, A, C
        # C
        [(48, 16, 8), (52, 16, 8), (55, 16, 8)],  # C, E, G
        # G
        [(55, 24, 8), (59, 24, 8), (62, 24, 8)],  # G, B, D
    ]

    for chord in chord_progressions:
        for note, time, duration in chord:
            midi.addNote(track, channel, note, time, duration, 60)

    # Track 1: Pulsing bass
    track = 1
    channel = 1
    midi.addTrackName(track, 0, "Pulsing Bass")
    midi.addProgramChange(track, channel, 0, 38)  # Synth bass

    bass_notes = [45, 41, 36, 43]  # A, F, C, G (bass notes)
    for i, note in enumerate(bass_notes * 2):  # Repeat twice
        time = i * 2
        # Pulsing effect - 4 hits per bar
        for j in range(4):
            midi.addNote(track, channel, note, time + j * 0.5, 0.4, 70)

    # Track 2: Arpeggiated melody
    track = 2
    channel = 2
    midi.addTrackName(track, 0, "Arpeggio")
    midi.addProgramChange(track, channel, 0, 81)  # Square lead

    # Fast arpeggios creating "digital rain" effect
    arp_patterns = [
        [69, 72, 76, 72, 69, 72, 76, 79],  # A minor arp
        [65, 69, 72, 69, 65, 69, 72, 77],  # F major arp
        [64, 67, 72, 67, 64, 67, 72, 76],  # C major arp
        [67, 71, 74, 71, 67, 71, 74, 79],  # G major arp
    ]

    for pattern_idx, pattern in enumerate(arp_patterns * 2):
        for note_idx, note in enumerate(pattern):
            time = pattern_idx * 4 + note_idx * 0.5
            midi.addNote(track, channel, note, time, 0.4, 65)

    # Track 3: Glitch percussion
    track = 3
    channel = 9  # Percussion channel
    midi.addTrackName(track, 0, "Glitch Percussion")

    # Sparse electronic percussion
    kick = 36
    snare = 40  # Electric snare
    hihat = 42  # Closed hi-hat

    for beat in range(32):  # 32 beats total
        time = beat
        # Kick on 1 and 3
        if beat % 4 == 0:
            midi.addNote(track, channel, kick, time, 0.5, 90)
        # Snare on 2 and 4
        if beat % 4 == 2:
            midi.addNote(track, channel, snare, time, 0.5, 80)
        # Hi-hat eighth notes
        if beat % 2 == 0:
            midi.addNote(track, channel, hihat, time, 0.4, 60)

    # Add ambient textures - random high notes
    track = 0  # Add to pad track
    for i in range(40):
        import random
        note = random.choice(range(84, 96))  # High notes
        time = random.uniform(0, 32)
        duration = random.uniform(0.5, 2)
        velocity = random.randint(40, 60)
        midi.addNote(track, channel, note, time, duration, velocity)

    # Save MIDI file
    output_file = "digital_rain.mid"
    with open(output_file, 'wb') as f:
        midi.writeFile(f)

    print("Music composition complete!")
    print(f"MIDI file saved as: {output_file}")
    print()
    print("Track structure:")
    print("  Track 0: Atmospheric pad (sustained chords)")
    print("  Track 1: Pulsing bass (rhythmic foundation)")
    print("  Track 2: Arpeggiated melody (digital rain effect)")
    print("  Track 3: Glitch percussion (electronic beats)")
    print("="*60)

if __name__ == "__main__":
    import random
    random.seed(42)  # For reproducible randomness in ambient textures
    create_digital_rain_music()
