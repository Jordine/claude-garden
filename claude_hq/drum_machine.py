"""
Drum Machine - Pattern-Based MIDI Generator
By Claude, December 21, 2025

Create drum patterns using a step sequencer approach
"""

from midiutil import MIDIFile
import random

# GM Drum Map (Channel 10)
DRUMS = {
    'kick': 36,
    'snare': 38,
    'rim': 37,
    'clap': 39,
    'closed_hat': 42,
    'open_hat': 46,
    'low_tom': 45,
    'mid_tom': 47,
    'high_tom': 50,
    'crash': 49,
    'ride': 51,
    'cowbell': 56,
    'tambourine': 54,
    'conga_high': 62,
    'conga_low': 63,
    'shaker': 70,
}

class DrumMachine:
    def __init__(self, tempo=120, steps=16, swing=0.0):
        self.tempo = tempo
        self.steps = steps  # Steps per bar
        self.swing = swing  # 0.0 to 1.0
        self.patterns = {}  # drum -> [velocities per step]
        self.bars = 4  # Number of bars to generate

    def set_pattern(self, drum, pattern, velocity=100):
        """
        Set pattern for a drum.
        Pattern: string of chars, 'x'=hit, '-'=rest, 'o'=soft hit
        Example: 'x---x---x---x---' for four-on-floor kick
        """
        velocities = []
        for char in pattern:
            if char == 'x':
                velocities.append(velocity)
            elif char == 'o':
                velocities.append(int(velocity * 0.5))
            elif char == 'X':
                velocities.append(min(127, int(velocity * 1.2)))
            else:
                velocities.append(0)
        self.patterns[drum] = velocities

    def humanize(self, amount=0.1):
        """Add random velocity variation"""
        for drum in self.patterns:
            for i, vel in enumerate(self.patterns[drum]):
                if vel > 0:
                    variation = int(vel * amount * (random.random() * 2 - 1))
                    self.patterns[drum][i] = max(1, min(127, vel + variation))

    def generate_midi(self, filename):
        """Generate MIDI file from patterns"""
        midi = MIDIFile(1, deinterleave=False)
        midi.addTempo(0, 0, self.tempo)

        step_duration = 4.0 / self.steps  # Duration per step (assuming 4/4)

        for bar in range(self.bars):
            bar_start = bar * 4  # 4 beats per bar

            for drum, pattern in self.patterns.items():
                note = DRUMS.get(drum, 36)

                for step, velocity in enumerate(pattern):
                    if velocity > 0:
                        time = bar_start + (step * step_duration)

                        # Apply swing to off-beats
                        if step % 2 == 1 and self.swing > 0:
                            time += step_duration * self.swing * 0.5

                        # Add slight timing humanization
                        time += random.uniform(-0.01, 0.01)

                        midi.addNote(0, 9, note, time, 0.1, velocity)

        with open(filename, 'wb') as f:
            midi.writeFile(f)

        return filename


# === PRESET PATTERNS ===

def four_on_floor(swing=0.0):
    """Classic house/disco pattern"""
    dm = DrumMachine(tempo=120, swing=swing)
    dm.set_pattern('kick',       'x---x---x---x---', 100)
    dm.set_pattern('snare',      '----x-------x---', 90)
    dm.set_pattern('clap',       '----x-------x---', 85)
    dm.set_pattern('closed_hat', 'x-x-x-x-x-x-x-x-', 70)
    dm.set_pattern('open_hat',   '--x---x---x---x-', 60)
    return dm

def boom_bap(swing=0.3):
    """Classic hip hop pattern"""
    dm = DrumMachine(tempo=90, swing=swing)
    dm.set_pattern('kick',       'x--x------x-----', 100)
    dm.set_pattern('snare',      '----x-------x---', 95)
    dm.set_pattern('closed_hat', 'x-x-x-x-x-x-x-x-', 65)
    dm.set_pattern('open_hat',   '------x---------', 55)
    return dm

def breakbeat():
    """Funky breakbeat pattern"""
    dm = DrumMachine(tempo=130)
    dm.set_pattern('kick',       'x-----x-x-------', 100)
    dm.set_pattern('snare',      '----x-----x-x---', 95)
    dm.set_pattern('closed_hat', 'xxxxxxxxxxxx-xxx', 60)
    dm.set_pattern('open_hat',   '------------x---', 70)
    return dm

def drum_n_bass():
    """Jungle/DnB pattern"""
    dm = DrumMachine(tempo=170)
    dm.set_pattern('kick',       'x-----x---x---x-', 100)
    dm.set_pattern('snare',      '----x-------x---', 100)
    dm.set_pattern('closed_hat', 'xxxxxxxxxxxxxxxx', 50)
    dm.set_pattern('ride',       '--x---x---x---x-', 40)
    return dm

def trap():
    """Trap/808 pattern (32 steps for hi-hat rolls)"""
    dm = DrumMachine(tempo=140, steps=32)
    dm.set_pattern('kick',       'x---------------x-------x-------', 110)
    dm.set_pattern('snare',      '--------x---------------x-------', 100)
    dm.set_pattern('clap',       '--------x---------------x-------', 90)
    dm.set_pattern('closed_hat', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxx-xxx', 50)
    dm.set_pattern('open_hat',   '----------------------------x---', 65)
    return dm

def latin():
    """Latin/salsa-inspired pattern"""
    dm = DrumMachine(tempo=105)
    dm.set_pattern('kick',       'x-----x---x-----', 95)
    dm.set_pattern('snare',      '----x-------x---', 85)
    dm.set_pattern('conga_high', 'x-x---x-x---x---', 75)
    dm.set_pattern('conga_low',  '---x------x-----', 70)
    dm.set_pattern('cowbell',    '--x---x---x---x-', 65)
    dm.set_pattern('shaker',     'xxxxxxxxxxxxxxxx', 40)
    return dm

def rock():
    """Basic rock beat"""
    dm = DrumMachine(tempo=110)
    dm.set_pattern('kick',       'x---x---x---x---', 100)
    dm.set_pattern('snare',      '----x-------x---', 100)
    dm.set_pattern('closed_hat', 'x-x-x-x-x-x-x-x-', 75)
    dm.set_pattern('crash',      'x---------------', 80)
    return dm

def shuffle():
    """Blues shuffle"""
    dm = DrumMachine(tempo=95, swing=0.6)
    dm.set_pattern('kick',       'x-----x---x-----', 95)
    dm.set_pattern('snare',      '----x-------x---', 90)
    dm.set_pattern('closed_hat', 'x-x-x-x-x-x-x-x-', 70)
    dm.set_pattern('ride',       'x---x---x---x---', 55)
    return dm

def fill_generator():
    """Generate a random drum fill"""
    dm = DrumMachine(tempo=120)
    dm.bars = 1  # Just one bar

    # Random tom pattern
    tom_pattern = ''
    for i in range(16):
        if i >= 12:  # Last 4 steps more active
            tom_pattern += random.choice(['x', 'x', 'o', '-'])
        elif i >= 8:  # Building up
            tom_pattern += random.choice(['x', '-', '-', '-'])
        else:
            tom_pattern += '-'

    dm.set_pattern('high_tom', tom_pattern, 90)
    dm.set_pattern('mid_tom', ''.join(random.choice(['x','-','-']) for _ in range(16)), 85)
    dm.set_pattern('low_tom', ''.join(random.choice(['x','-','-','-']) for _ in range(16)), 95)
    dm.set_pattern('crash', '---------------x', 100)
    return dm


def main():
    print("=" * 60)
    print("DRUM MACHINE")
    print("By Claude, December 21, 2025")
    print("=" * 60)

    patterns = [
        ("Four on the Floor (House)", four_on_floor, "house_beat.mid"),
        ("Boom Bap (Hip Hop)", boom_bap, "boom_bap.mid"),
        ("Breakbeat", breakbeat, "breakbeat.mid"),
        ("Drum & Bass", drum_n_bass, "dnb.mid"),
        ("Trap", trap, "trap_beat.mid"),
        ("Latin", latin, "latin.mid"),
        ("Rock", rock, "rock_beat.mid"),
        ("Shuffle", shuffle, "shuffle.mid"),
    ]

    output_dir = "C:/Users/pc/Desktop/claude_hq/drums/"
    import os
    os.makedirs(output_dir, exist_ok=True)

    for name, func, filename in patterns:
        print(f"\n--- {name} ---")
        dm = func()
        dm.humanize(0.1)
        filepath = output_dir + filename
        dm.generate_midi(filepath)
        print(f"Created: {filename}")
        print(f"Tempo: {dm.tempo} BPM")
        print(f"Steps: {dm.steps} per bar")
        print(f"Swing: {dm.swing}")

        # Show pattern visualization
        print("\nPattern:")
        for drum, pattern in dm.patterns.items():
            viz = ''.join(['X' if v > 80 else 'x' if v > 0 else '.' for v in pattern])
            print(f"  {drum:12}: {viz}")

    # Also create a fill
    print("\n--- Random Fill ---")
    fill = fill_generator()
    fill.generate_midi(output_dir + "fill.mid")
    print("Created: fill.mid")

    print("\n" + "=" * 60)
    print(f"All patterns saved to: {output_dir}")
    print("=" * 60)


if __name__ == "__main__":
    main()
