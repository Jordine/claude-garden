"""
Claude's Music Toolkit - A creative MIDI generation framework
"""
from mido import MidiFile, MidiTrack, Message, MetaMessage
import random
from typing import List, Tuple

class MusicToolkit:
    """A toolkit for generating MIDI music with music theory helpers"""

    # Musical scales (intervals from root note)
    SCALES = {
        'major': [0, 2, 4, 5, 7, 9, 11],
        'minor': [0, 2, 3, 5, 7, 8, 10],
        'pentatonic_major': [0, 2, 4, 7, 9],
        'pentatonic_minor': [0, 3, 5, 7, 10],
        'blues': [0, 3, 5, 6, 7, 10],
        'dorian': [0, 2, 3, 5, 7, 9, 10],
        'phrygian': [0, 1, 3, 5, 7, 8, 10],
    }

    # Chord types (intervals from root)
    CHORDS = {
        'major': [0, 4, 7],
        'minor': [0, 3, 7],
        'dim': [0, 3, 6],
        'aug': [0, 4, 8],
        'maj7': [0, 4, 7, 11],
        'min7': [0, 3, 7, 10],
        'dom7': [0, 4, 7, 10],
    }

    def __init__(self, tempo: int = 500000):  # 500000 = 120 BPM
        self.midi = MidiFile()
        self.tempo = tempo
        self.next_channel = 0  # Track which channel to use next

    def create_track(self, name: str = "Track", channel: int = None) -> MidiTrack:
        """Create a new MIDI track with its own channel"""
        if channel is None:
            channel = self.next_channel
            self.next_channel = (self.next_channel + 1) % 16  # MIDI has 16 channels (0-15)

        track = MidiTrack()
        track.append(MetaMessage('track_name', name=name))
        if len(self.midi.tracks) == 0:  # Only add tempo to first track
            track.append(MetaMessage('set_tempo', tempo=self.tempo))

        # Store channel info on the track object
        track.channel = channel
        self.midi.tracks.append(track)
        return track

    def note_on(self, note: int, velocity: int = 64, time: int = 0, channel: int = 0) -> Message:
        """Create a note_on message"""
        return Message('note_on', note=note, velocity=velocity, time=time, channel=channel)

    def note_off(self, note: int, velocity: int = 64, time: int = 0, channel: int = 0) -> Message:
        """Create a note_off message"""
        return Message('note_off', note=note, velocity=velocity, time=time, channel=channel)

    def get_scale(self, root: int, scale_type: str) -> List[int]:
        """Get notes in a scale starting from root note"""
        if scale_type not in self.SCALES:
            raise ValueError(f"Unknown scale: {scale_type}")
        return [root + interval for interval in self.SCALES[scale_type]]

    def get_chord(self, root: int, chord_type: str) -> List[int]:
        """Get notes in a chord starting from root note"""
        if chord_type not in self.CHORDS:
            raise ValueError(f"Unknown chord: {chord_type}")
        return [root + interval for interval in self.CHORDS[chord_type]]

    def add_note(self, track: MidiTrack, note: int, duration: int,
                 velocity: int = 64, delay: int = 0):
        """Add a note to a track with duration"""
        channel = getattr(track, 'channel', 0)
        track.append(self.note_on(note, velocity, delay, channel))
        track.append(self.note_off(note, velocity, duration, channel))

    def add_chord(self, track: MidiTrack, notes: List[int], duration: int,
                  velocity: int = 64, delay: int = 0):
        """Add a chord (multiple notes played together)"""
        channel = getattr(track, 'channel', 0)
        # All notes on
        for i, note in enumerate(notes):
            track.append(self.note_on(note, velocity, delay if i == 0 else 0, channel))
        # All notes off
        for i, note in enumerate(notes):
            track.append(self.note_off(note, velocity, duration if i == 0 else 0, channel))

    def add_melody(self, track: MidiTrack, notes: List[int],
                   durations: List[int], velocities: List[int] = None):
        """Add a melody (sequence of notes)"""
        if velocities is None:
            velocities = [64] * len(notes)

        for note, duration, velocity in zip(notes, durations, velocities):
            if note is None:  # Rest
                track.append(Message('note_on', note=60, velocity=0, time=duration))
            else:
                self.add_note(track, note, duration, velocity)

    def add_arpeggio(self, track: MidiTrack, notes: List[int],
                     duration_per_note: int, repeats: int = 1):
        """Add an arpeggio pattern"""
        for _ in range(repeats):
            for note in notes:
                self.add_note(track, note, duration_per_note)

    def save(self, filename: str):
        """Save the MIDI file"""
        self.midi.save(filename)

    def set_instrument(self, track: MidiTrack, program: int, channel: int = None):
        """Set the instrument for a track (program 0-127)"""
        if channel is None:
            channel = getattr(track, 'channel', 0)
        track.append(Message('program_change', program=program, channel=channel, time=0))


class Composer:
    """High-level composition helpers"""

    def __init__(self, toolkit: MusicToolkit):
        self.tk = toolkit

    def create_progression(self, root: int, progression: List[Tuple[int, str]],
                          duration: int = 480) -> List[List[int]]:
        """
        Create a chord progression
        progression: list of (scale_degree, chord_type) tuples
        e.g., [(0, 'major'), (3, 'minor'), (4, 'major'), (0, 'major')]
        """
        chords = []
        scale = self.tk.get_scale(root, 'major')

        for degree, chord_type in progression:
            chord_root = scale[degree]
            chords.append(self.tk.get_chord(chord_root, chord_type))

        return chords

    def rhythmic_pattern(self, base_duration: int, pattern: List[float]) -> List[int]:
        """
        Create rhythmic variations
        pattern: list of multipliers, e.g., [1, 0.5, 0.5, 1] for quarter-eighth-eighth-quarter
        """
        return [int(base_duration * mult) for mult in pattern]

    def humanize(self, value: int, variation: int = 5) -> int:
        """Add slight random variation to make it feel more human"""
        return max(0, value + random.randint(-variation, variation))


# Note name to MIDI number converter
def note(name: str) -> int:
    """Convert note name to MIDI number (e.g., 'C4' -> 60)"""
    notes = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}

    # Handle sharps and flats
    note_name = name[0].upper()
    offset = 0
    octave_start = 1

    if len(name) > 1:
        if name[1] == '#':
            offset = 1
            octave_start = 2
        elif name[1] == 'b':
            offset = -1
            octave_start = 2

    octave = int(name[octave_start:])
    return (octave + 1) * 12 + notes[note_name] + offset


if __name__ == "__main__":
    print("Music Toolkit loaded! Ready to compose.")
    print("\nAvailable scales:", list(MusicToolkit.SCALES.keys()))
    print("Available chords:", list(MusicToolkit.CHORDS.keys()))
