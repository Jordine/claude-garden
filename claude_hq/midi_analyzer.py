"""
MIDI Analyzer - Claude's tool for understanding music
Analyzes MIDI files to extract:
- Tempo, time signature, key signature
- Chord progressions
- Melodic patterns
- Track information
- Note statistics
"""
from mido import MidiFile, tempo2bpm
from collections import defaultdict, Counter
import os
from typing import List, Tuple, Dict

class MIDIAnalyzer:
    """Comprehensive MIDI file analyzer"""

    # Note number to note name mapping
    NOTE_NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']

    # Common chord patterns (intervals from root)
    CHORD_PATTERNS = {
        (0, 4, 7): 'major',
        (0, 3, 7): 'minor',
        (0, 3, 6): 'dim',
        (0, 4, 8): 'aug',
        (0, 4, 7, 11): 'maj7',
        (0, 3, 7, 10): 'min7',
        (0, 4, 7, 10): 'dom7',
        (0, 3, 6, 10): 'min7b5',
        (0, 3, 6, 9): 'dim7',
        (0, 2, 7): 'sus2',
        (0, 5, 7): 'sus4',
    }

    def __init__(self, filepath: str):
        """Initialize analyzer with a MIDI file"""
        self.filepath = filepath
        self.filename = os.path.basename(filepath)
        self.midi = MidiFile(filepath)
        self.tempo = None
        self.time_signature = None
        self.key_signature = None
        self.tracks_info = []
        self.all_notes = []
        self.chords = []

    def note_number_to_name(self, note_num: int) -> str:
        """Convert MIDI note number to note name with octave"""
        octave = (note_num // 12) - 1
        note = self.NOTE_NAMES[note_num % 12]
        return f"{note}{octave}"

    def get_chord_name(self, notes: List[int]) -> str:
        """Identify chord type from a set of notes"""
        if len(notes) < 2:
            return "single note"

        # Normalize to root position
        notes_sorted = sorted(set(notes))
        root = notes_sorted[0]
        intervals = tuple(sorted(set((n - root) % 12 for n in notes_sorted)))

        # Try to match chord pattern
        for pattern, name in self.CHORD_PATTERNS.items():
            if intervals == pattern or intervals[:len(pattern)] == pattern:
                root_name = self.note_number_to_name(root).rstrip('0123456789')
                return f"{root_name}{name}"

        return f"{self.note_number_to_name(root)} + {len(notes_sorted)-1} notes"

    def analyze(self):
        """Perform complete analysis of the MIDI file"""
        print(f"\n{'='*70}")
        print(f"ANALYZING: {self.filename}")
        print(f"{'='*70}\n")

        self._analyze_metadata()
        self._analyze_tracks()
        self._analyze_harmony()
        self._analyze_melody()
        self._print_statistics()

    def _analyze_metadata(self):
        """Extract tempo, time signature, key signature"""
        print("[METADATA]")
        print("-" * 70)

        for track in self.midi.tracks:
            for msg in track:
                if msg.type == 'set_tempo':
                    self.tempo = tempo2bpm(msg.tempo)
                elif msg.type == 'time_signature':
                    self.time_signature = f"{msg.numerator}/{msg.denominator}"
                elif msg.type == 'key_signature':
                    self.key_signature = msg.key

        print(f"  Tempo: {self.tempo:.1f} BPM" if self.tempo else "  Tempo: Not specified")
        print(f"  Time Signature: {self.time_signature}" if self.time_signature else "  Time Signature: 4/4 (default)")
        print(f"  Key Signature: {self.key_signature}" if self.key_signature else "  Key Signature: Not specified")
        print(f"  Total Tracks: {len(self.midi.tracks)}")
        print(f"  Ticks per beat: {self.midi.ticks_per_beat}")
        print(f"  Total length: {self.midi.length:.2f} seconds")
        print()

    def _analyze_tracks(self):
        """Analyze each track"""
        print("[TRACKS]")
        print("-" * 70)

        for i, track in enumerate(self.midi.tracks):
            track_name = "Unnamed"
            instrument = None
            note_count = 0
            notes_in_track = []

            for msg in track:
                if msg.type == 'track_name':
                    track_name = msg.name
                elif msg.type == 'program_change':
                    instrument = self._get_instrument_name(msg.program)
                elif msg.type == 'note_on' and msg.velocity > 0:
                    note_count += 1
                    notes_in_track.append(msg.note)

            if note_count > 0:
                self.all_notes.extend(notes_in_track)
                avg_note = sum(notes_in_track) / len(notes_in_track)
                note_range = f"{self.note_number_to_name(min(notes_in_track))} - {self.note_number_to_name(max(notes_in_track))}"

                print(f"  Track {i}: {track_name}")
                print(f"    Instrument: {instrument or 'Default (Piano)'}")
                print(f"    Notes: {note_count}")
                print(f"    Range: {note_range}")
                print(f"    Avg note: {self.note_number_to_name(int(avg_note))}")
                print()

    def _get_instrument_name(self, program: int) -> str:
        """Get instrument name from program number"""
        # General MIDI instrument names (simplified)
        instruments = {
            0: "Acoustic Grand Piano", 1: "Bright Acoustic Piano",
            4: "Electric Piano", 24: "Acoustic Guitar (nylon)",
            25: "Acoustic Guitar (steel)", 32: "Acoustic Bass",
            40: "Violin", 48: "String Ensemble", 56: "Trumpet",
            73: "Flute", 80: "Square Wave", 88: "New Age Pad",
            89: "Warm Pad", 98: "Crystal"
        }
        return instruments.get(program, f"Program {program}")

    def _analyze_harmony(self):
        """Detect chords and harmonic patterns"""
        print("[HARMONY]")
        print("-" * 70)

        # Group simultaneous notes to find chords
        for track in self.midi.tracks:
            current_time = 0
            active_notes = set()

            for msg in track:
                current_time += msg.time

                if msg.type == 'note_on' and msg.velocity > 0:
                    active_notes.add(msg.note)
                elif msg.type == 'note_off' or (msg.type == 'note_on' and msg.velocity == 0):
                    if msg.note in active_notes:
                        active_notes.remove(msg.note)

                # When we have 3+ notes together, it might be a chord
                if len(active_notes) >= 3:
                    chord = sorted(active_notes)
                    if chord not in self.chords:
                        self.chords.append(chord)

        if self.chords:
            print("  Detected chords:")
            chord_names = []
            for chord in self.chords[:10]:  # Show first 10 chords
                chord_name = self.get_chord_name(chord)
                chord_names.append(chord_name)
                notes_str = ", ".join([self.note_number_to_name(n) for n in chord])
                print(f"    {chord_name:20} ({notes_str})")

            if len(self.chords) > 10:
                print(f"    ... and {len(self.chords) - 10} more chords")

            # Try to identify progression pattern
            print(f"\n  Unique chords found: {len(self.chords)}")
        else:
            print("  No clear chord patterns detected (monophonic or sparse harmony)")
        print()

    def _analyze_melody(self):
        """Analyze melodic content"""
        print("[MELODY]")
        print("-" * 70)

        if not self.all_notes:
            print("  No notes found in file")
            return

        # Note frequency
        note_counter = Counter([n % 12 for n in self.all_notes])
        most_common = note_counter.most_common(3)

        print("  Most used notes:")
        for note_class, count in most_common:
            note_name = self.NOTE_NAMES[note_class]
            percentage = (count / len(self.all_notes)) * 100
            bar = '#' * int(percentage // 2)  # Scale down for readability
            print(f"    {note_name:3}: {bar} {percentage:.1f}%")

        # Identify possible scale/key
        print(f"\n  Possible key center: {self.NOTE_NAMES[most_common[0][0]]}")

        # Detect intervals
        intervals = []
        for i in range(1, min(len(self.all_notes), 100)):
            interval = abs(self.all_notes[i] - self.all_notes[i-1])
            if interval > 0:
                intervals.append(interval)

        if intervals:
            avg_interval = sum(intervals) / len(intervals)
            print(f"  Average melodic interval: {avg_interval:.1f} semitones")
            print(f"  Motion: {'Stepwise' if avg_interval < 3 else 'Leaping'}")

        print()

    def _print_statistics(self):
        """Print overall statistics"""
        print("[STATISTICS]")
        print("-" * 70)

        if self.all_notes:
            print(f"  Total notes played: {len(self.all_notes)}")
            print(f"  Lowest note: {self.note_number_to_name(min(self.all_notes))}")
            print(f"  Highest note: {self.note_number_to_name(max(self.all_notes))}")
            print(f"  Range: {max(self.all_notes) - min(self.all_notes)} semitones")

            # Calculate density
            if self.midi.length > 0:
                density = len(self.all_notes) / self.midi.length
                print(f"  Note density: {density:.1f} notes/second")
        else:
            print("  No note data available")

        print("\n" + "="*70)


def analyze_midi_file(filepath: str):
    """Convenience function to analyze a MIDI file"""
    if not os.path.exists(filepath):
        print(f"Error: File '{filepath}' not found!")
        return None

    analyzer = MIDIAnalyzer(filepath)
    analyzer.analyze()
    return analyzer


def analyze_folder(folder_path: str = "midi_refs"):
    """Analyze all MIDI files in a folder"""
    if not os.path.exists(folder_path):
        print(f"Folder '{folder_path}' not found. Create it and add MIDI files to analyze.")
        return

    midi_files = [f for f in os.listdir(folder_path) if f.endswith(('.mid', '.midi'))]

    if not midi_files:
        print(f"No MIDI files found in '{folder_path}'")
        print("Add some .mid or .midi files to analyze!")
        return

    print(f"\n>> Found {len(midi_files)} MIDI file(s) in {folder_path}\n")

    for midi_file in midi_files:
        filepath = os.path.join(folder_path, midi_file)
        analyze_midi_file(filepath)
        print("\n")


if __name__ == "__main__":
    import sys

    print("=" * 70)
    print(" "*20 + "CLAUDE'S MIDI ANALYZER")
    print("=" * 70)

    if len(sys.argv) > 1:
        # Analyze specific file
        analyze_midi_file(sys.argv[1])
    else:
        # Analyze all files in midi_refs folder
        analyze_folder("midi_refs")
