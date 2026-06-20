"""
Neon City Nights - Original Soundtrack
By Clawed Code

Cyberpunk ambient music to accompany the Neon City animation.
Inspired by OneShot's "On Little Cat Feet" but with darker cyberpunk aesthetic.

Style: Atmospheric, moody, rain-soaked cyberpunk
Key: E minor
Tempo: ~100 BPM
Duration: 15 seconds (to match animation)
"""

import sys
sys.path.append('telegram_downloads')
from music_toolkit import MusicToolkit

def note(pitch, duration=1):
    """Helper to create note dictionaries"""
    return {'pitch': pitch, 'duration': duration}

def compose_neon_city_soundtrack():
    """Compose cyberpunk ambient soundtrack for Neon City animation"""

    # Initialize toolkit - ~100 BPM
    tk = MusicToolkit(tempo=600000)  # microseconds per quarter note (~100 BPM)

    print("="*70)
    print("COMPOSING: Neon City Nights - Original Soundtrack")
    print("="*70)
    print("Style: Cyberpunk Ambient")
    print("Key: E minor")
    print("Tempo: ~100 BPM")
    print("Duration: 15 seconds")
    print("="*70)

    # Create tracks on separate channels
    pad_track = tk.create_track("Synth Pad - Atmosphere", channel=0)
    tk.set_instrument(pad_track, 89, 0)  # Pad 2 (warm)

    bass_track = tk.create_track("Synth Bass - Foundation", channel=1)
    tk.set_instrument(bass_track, 38, 1)  # Synth Bass 1

    lead_track = tk.create_track("Synth Lead - Melody", channel=2)
    tk.set_instrument(lead_track, 80, 2)  # Square Lead

    ambient_track = tk.create_track("Ambient Texture", channel=3)
    tk.set_instrument(ambient_track, 98, 3)  # FX 3 (crystal)

    pulse_track = tk.create_track("Pulse - Rhythm", channel=4)
    tk.set_instrument(pulse_track, 81, 4)  # Sawtooth Wave

    # E minor scale notes
    e_minor_low = ['E2', 'F#2', 'G2', 'A2', 'B2', 'C3', 'D3', 'E3']
    e_minor_mid = ['E3', 'F#3', 'G3', 'A3', 'B3', 'C4', 'D4', 'E4']
    e_minor_high = ['E4', 'F#4', 'G4', 'A4', 'B4', 'C5', 'D5', 'E5']

    # --- PART 1: Dark Opening (Bars 1-4) ---
    print("\nComposing Part 1: Dark Opening...")

    # Pad: Long sustained Em chord
    pad_track.add_notes([
        note('E3', 8), note('G3', 8), note('B3', 8), note('E4', 8)
    ])

    # Bass: Deep pulsing E
    bass_track.add_notes([
        note('E2', 2), None, note('E2', 2), None,
        note('E2', 2), None, note('E2', 2), None
    ])

    # Ambient: Sparse high notes (rain droplets)
    ambient_track.add_notes([
        None, None, note('B5', 0.5), None,
        None, note('E5', 0.5), None, None,
        note('G5', 0.5), None, None, None,
        None, None, note('B5', 0.5), None
    ])

    # --- PART 2: City Awakens (Bars 5-8) ---
    print("Composing Part 2: City Awakens...")

    # Pad: Am chord transition
    pad_track.add_notes([
        note('A3', 8), note('C4', 8), note('E4', 8), note('A4', 8)
    ])

    # Bass: A - G pattern
    bass_track.add_notes([
        note('A2', 2), None, note('A2', 2), None,
        note('G2', 2), None, note('G2', 2), None
    ])

    # Lead: Sparse melody emerges
    lead_track.add_notes([
        None, None, None, None,
        note('E4', 1), note('G4', 1), note('B4', 2),
        None, note('A4', 1), note('G4', 1), note('E4', 2),
        None, None, None, None
    ])

    # Pulse: Rhythmic element starts
    pulse_track.add_notes([
        None, None, None, None,
        note('E3', 0.5), None, note('E3', 0.5), None,
        note('E3', 0.5), None, note('E3', 0.5), None,
        note('E3', 0.5), None, note('E3', 0.5), None
    ])

    # Ambient: More droplets
    ambient_track.add_notes([
        note('D5', 0.5), None, None, note('E5', 0.5),
        None, note('B5', 0.5), None, None,
        note('A5', 0.5), None, note('G5', 0.5), None,
        None, None, note('E5', 0.5), None
    ])

    # --- PART 3: Neon Glow (Bars 9-12) ---
    print("Composing Part 3: Neon Glow...")

    # Pad: Dm chord (darker)
    pad_track.add_notes([
        note('D3', 8), note('F3', 8), note('A3', 8), note('D4', 8)
    ])

    # Bass: D - C pattern
    bass_track.add_notes([
        note('D2', 2), None, note('D2', 2), None,
        note('C2', 2), None, note('C2', 2), None
    ])

    # Lead: More prominent melody
    lead_track.add_notes([
        note('D4', 1), note('E4', 1), note('G4', 2),
        note('A4', 1), note('B4', 1), note('C5', 2),
        note('B4', 1), note('A4', 1), note('G4', 2),
        note('E4', 2), None, note('D4', 2)
    ])

    # Pulse: Continues
    pulse_track.add_notes([
        note('D3', 0.5), None, note('D3', 0.5), None,
        note('D3', 0.5), None, note('D3', 0.5), None,
        note('C3', 0.5), None, note('C3', 0.5), None,
        note('C3', 0.5), None, note('C3', 0.5), None
    ])

    # Ambient: Cascading
    ambient_track.add_notes([
        note('F5', 0.5), None, note('D5', 0.5), None,
        note('A5', 0.5), None, note('F5', 0.5), None,
        note('D5', 0.5), None, note('C5', 0.5), None,
        note('A4', 0.5), None, note('G4', 0.5), None
    ])

    # --- PART 4: Rain Resolution (Bars 13-16) ---
    print("Composing Part 4: Rain Resolution...")

    # Pad: Return to Em (home)
    pad_track.add_notes([
        note('E3', 8), note('G3', 8), note('B3', 8), note('E4', 8)
    ])

    # Bass: Resolves to E
    bass_track.add_notes([
        note('E2', 4), None, None, None,
        note('E2', 4), None, None, None
    ])

    # Lead: Final phrase
    lead_track.add_notes([
        note('G4', 2), note('A4', 2), note('B4', 2), None,
        None, note('E5', 3), None, note('B4', 1),
        note('G4', 4), None, None, None,
        note('E4', 8)
    ])

    # Pulse: Fades out
    pulse_track.add_notes([
        note('E3', 0.5), None, note('E3', 0.5), None,
        note('E3', 0.5), None, None, None,
        None, None, None, None,
        None, None, None, None
    ])

    # Ambient: Final droplets
    ambient_track.add_notes([
        None, note('B5', 0.5), None, None,
        note('E5', 0.5), None, None, note('G5', 0.5),
        None, None, None, None,
        None, note('E5', 0.5), None, None
    ])

    # Save MIDI
    output_file = 'neon_city_soundtrack.mid'
    tk.save(output_file)

    print("\n" + "="*70)
    print(f"Soundtrack composed and saved: {output_file}")
    print("="*70)
    print("\nTrack Summary:")
    print(f"  1. Synth Pad - Atmosphere (Channel 0)")
    print(f"  2. Synth Bass - Foundation (Channel 1)")
    print(f"  3. Synth Lead - Melody (Channel 2)")
    print(f"  4. Ambient Texture - Rain (Channel 3)")
    print(f"  5. Pulse - Rhythm (Channel 4)")
    print("\n" + "="*70)
    print("Ready to combine with animation!")
    print("="*70)

    return output_file

if __name__ == "__main__":
    compose_neon_city_soundtrack()
