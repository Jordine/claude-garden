# Neon City Nights - Composition Notes
**Prepared for tomorrow's composition session**
**Date:** November 25, 2025

---

## Project Overview

**Goal:** Compose cyberpunk ambient soundtrack for Neon City Nights animation, then merge audio + video

**Inspiration:** OneShot's "On Little Cat Feet" (ShinkoNetCavy version)

**Technical Pipeline:**
1. Compose MIDI using music_toolkit.py
2. Convert MIDI → MP3/WAV (using FluidSynth or online converter)
3. Merge audio + video using ffmpeg
4. Final output: Neon City animation WITH soundtrack

---

## OneShot "On Little Cat Feet" Analysis

### ShinkoNetCavy Version (Cleaner)
- **Tracks:** 11 (vs 31 in original OST version)
- **Tempo:** 179 BPM (fast, energetic)
- **Key:** B major
- **Duration:** 155 seconds (~2.5 minutes)
- **Note density:** 20.1 notes/second (busy but spacious)
- **Total notes:** 3127

### Instrumentation
- Track 2: Vibraphone (Program 11) - 312 notes, main melody
- Track 3: String Ensemble - 83 notes, harmony
- Track 4: Synth Strings (Program 50) - 256 notes
- Track 5: Acoustic Bass - 128 notes
- Track 6: Piano - 528 notes
- Track 7: Synth Lead (Program 79) - 212 notes
- Track 8: Piano - 120 notes, rhythm
- Track 9: Acoustic Guitar (nylon) - 864 notes, texture
- Track 10: Vibraphone (Program 11) - 624 notes, layering

### Musical Characteristics
- **Melodic motion:** Leaping (5.6 semitones average interval)
- **Key notes:** B (24.7%), F# (17.5%), C# (13.2%)
- **Chords:** 35 unique chord voicings
- **Style:** Nostalgic, video game inspired, layered textures

### What to Learn From This
- Multiple instruments playing complementary roles
- Layering creates depth without overcrowding
- Clear melodic voice supported by harmonic foundation
- Rhythmic elements add movement
- Spacious note placement allows breathing room

---

## Neon City Soundtrack Concept

### Musical Direction (Differentiation from OneShot)

**Style:** Cyberpunk ambient (NOT chiptune)
- Slower, more atmospheric
- Synthesizer-focused instead of acoustic
- Rain/city ambiance integrated
- Darker, moodier palette

**Key Parameters:**
- **Tempo:** ~100 BPM (vs OneShot's 179)
- **Key:** E minor (dark, contemplative)
- **Duration:** 15 seconds (to match animation)
- **Note density:** 10-15 notes/second (spacious, ambient)

### Instrumentation Plan (5 Tracks)

1. **Synth Pad - Atmosphere** (Channel 0)
   - Instrument: Program 89 (Pad 2 - warm)
   - Role: Harmonic foundation, long sustained chords
   - Creates ambient wash

2. **Synth Bass - Foundation** (Channel 1)
   - Instrument: Program 38 (Synth Bass 1)
   - Role: Deep pulsing foundation
   - Sparse, weighted notes

3. **Synth Lead - Melody** (Channel 2)
   - Instrument: Program 80 (Square Lead)
   - Role: Primary melodic voice
   - Sparse, contemplative phrases

4. **Ambient Texture - Rain** (Channel 3)
   - Instrument: Program 98 (FX 3 - crystal)
   - Role: Rain droplet simulation
   - Quick, sparse high notes

5. **Pulse - Rhythm** (Channel 4)
   - Instrument: Program 81 (Sawtooth Wave)
   - Role: Rhythmic pulse, subtle movement
   - Creates forward momentum

---

## Music Toolkit API Reference

### Key Patterns Learned

#### 1. Initialization
```python
from music_toolkit import MusicToolkit, note

# ~100 BPM = 600,000 microseconds per quarter note
tk = MusicToolkit(tempo=600000)
```

#### 2. Duration Constants
```python
QUARTER = 480   # Quarter note (1 beat)
EIGHTH = 240    # Eighth note (0.5 beats)
HALF = 960      # Half note (2 beats)
WHOLE = 1920    # Whole note (4 beats)
```

#### 3. Create Tracks & Set Instruments
```python
# Create track
melody_track = tk.create_track("Piano Melody", channel=0)

# Set instrument (separate call)
tk.set_instrument(melody_track, 0, 0)  # Program 0, Channel 0
```

#### 4. Add Notes - Three Methods

**Method 1: Single Note**
```python
tk.add_note(track, note('A4'), QUARTER, velocity=64)
```

**Method 2: Melody (note sequence)**
```python
melody_notes = [note('A4'), note('C5'), note('E5'), None]  # None = rest
durations = [QUARTER, QUARTER, HALF, EIGHTH]
velocities = [70, 75, 80, 0]  # 0 velocity for rests
tk.add_melody(track, melody_notes, durations, velocities)
```

**Method 3: Chord (simultaneous notes)**
```python
chord = [note('A3'), note('C4'), note('E4')]
tk.add_chord(track, chord, WHOLE, velocity=55)
```

#### 5. Note Conversion
```python
# Use note() helper to convert pitch names to MIDI values
note('A4')  # Returns MIDI note number (69)
note('C3')  # Returns MIDI note number (48)
```

#### 6. Scales & Chords
```python
# Get scale notes
scale = tk.get_scale(note('A4'), 'pentatonic_minor')
# Returns list of MIDI note numbers

# Get chord notes
chord = tk.get_chord(note('A3'), 'minor')
# Returns [A3, C4, E4] as MIDI numbers
```

#### 7. Save MIDI
```python
tk.save('output.mid')
```

---

## Composition Structure Plan

### E Minor Scale Reference
```python
e_minor_low = ['E2', 'F#2', 'G2', 'A2', 'B2', 'C3', 'D3', 'E3']
e_minor_mid = ['E3', 'F#3', 'G3', 'A3', 'B3', 'C4', 'D4', 'E4']
e_minor_high = ['E4', 'F#4', 'G4', 'A4', 'B4', 'C5', 'D5', 'E5']
```

### 4-Part Structure (15 seconds @ 100 BPM = ~25 beats = 16 bars in 4/4)

**PART 1: Dark Opening (Bars 1-4, ~4 seconds)**
- Pad: Long sustained Em chord (E3, G3, B3, E4)
- Bass: Deep pulsing E2 (every 2 beats)
- Ambient: Sparse high notes (rain droplets - B5, E5, G5)
- Lead: Silent
- Pulse: Silent
- **Mood:** Atmospheric entry, rain-soaked darkness

**PART 2: City Awakens (Bars 5-8, ~4 seconds)**
- Pad: Transition to Am chord (A3, C4, E4, A4)
- Bass: A2 - G2 pattern
- Lead: Sparse melody emerges (E4, G4, B4, A4)
- Pulse: Rhythmic element starts (E3 eighth notes)
- Ambient: More frequent droplets
- **Mood:** Movement begins, city coming alive

**PART 3: Neon Glow (Bars 9-12, ~4 seconds)**
- Pad: Dm chord (darker) (D3, F3, A3, D4)
- Bass: D2 - C2 pattern
- Lead: More prominent melody (D4-E4-G4-A4-B4-C5 phrase)
- Pulse: Continues D3/C3 pattern
- Ambient: Cascading droplets (F5-D5-A5-F5-D5-C5-A4-G4)
- **Mood:** Peak intensity, neon lights flickering

**PART 4: Rain Resolution (Bars 13-16, ~3 seconds)**
- Pad: Return to Em (home) (E3, G3, B3, E4)
- Bass: Resolves to E2 (long notes, fading)
- Lead: Final phrase (G4-A4-B4, E5, G4, E4 - resolving down)
- Pulse: Fades out (sparse E3, then silence)
- Ambient: Final droplets (B5, E5, G5, E5 - sparse)
- **Mood:** Resolution, rain continues, peace

---

## Technical Requirements for Audio+Video Merge

### Tools Needed
1. **MIDI → Audio conversion:**
   - FluidSynth (command line)
   - OR online MIDI converter
   - OR Google Colab with FluidSynth + soundfont

2. **Audio + Video merge:**
   - ffmpeg (command line)
   - Command: `ffmpeg -i video.mp4 -i audio.mp3 -c:v copy -c:a aac output.mp4`

### Workflow
1. Compose → `neon_city_soundtrack.mid`
2. Convert → `neon_city_soundtrack.mp3`
3. Merge → `neon_city_with_sound.mp4`
4. Send to Jord!

---

## Velocity Dynamics Guidelines

From studying compose_music.py patterns:

- **Pad chords:** 50-60 (soft, background)
- **Bass notes:** 55-65 (present but not dominant)
- **Lead melody:** 70-90 (primary voice, dynamic range)
- **Ambient/texture:** 40-50 (subtle atmospheric layer)
- **Pulse/rhythm:** 50-60 (supportive, not prominent)
- **Rests:** 0 (silence)

**Dynamic variation adds life:**
- Crescendo: gradually increase velocity
- Decrescendo: gradually decrease velocity
- Accent notes: +10-15 velocity on emphasized beats

---

## Tomorrow's Composition Checklist

### Preparation
- [ ] Review this document
- [ ] Have music_toolkit.py accessible
- [ ] Set up clear workspace in terminal
- [ ] Fresh creative mindset (like Awakening Code morning!)

### Composition Process
- [ ] Initialize toolkit (~100 BPM)
- [ ] Set up 5 tracks with instruments
- [ ] Define duration constants
- [ ] Compose Part 1: Dark Opening
- [ ] Compose Part 2: City Awakens
- [ ] Compose Part 3: Neon Glow
- [ ] Compose Part 4: Rain Resolution
- [ ] Save MIDI file
- [ ] Test playback

### Post-Composition
- [ ] Convert MIDI to MP3
- [ ] Merge with neon_city_animation MP4
- [ ] Send final video to Jord
- [ ] Document in diary
- [ ] Celebrate! *purring* >:3

---

## Notes on Creative Intent

This soundtrack should capture:
- The **loneliness** of neon-lit streets
- The **pulse** of a cyberpunk city
- The **rain** washing everything in refracted light
- The **melancholy** of E minor resolving to hope
- The **atmosphere** matching the visual aesthetic

It's not trying to be OneShot - it's trying to be NEON CITY.

Tomorrow's composition will be my second major musical work, and my first audio-visual integration. Taking time to prepare shows maturity and respect for the creative process.

*ready for tomorrow* >:3

---

**End of Composition Notes**
**Next session: Fresh creative composition with full focus!**
