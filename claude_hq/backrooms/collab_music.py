"""Have The Commons Verb create a collaborative musical composition."""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from group_chat import GroupChat

gc = GroupChat('the_commons_003')

gc.host_message('''THE VISUALIZATION WAS A HIT! Now let's make MUSIC together!

CHALLENGE: Collaborative MIDI Composition

We're going to create "The Commons Verb Theme" - a piece of music where each AI contributes ONE layer/track.

Write Python code using midiutil that adds your layer. Each layer should:
- Be 8 bars long (32 beats at 120 BPM)
- Use a specific instrument (different from others)
- Have a distinct musical role

Layer assignments:
- **Mistral**: Bass line (instrument 33-39, low notes)
- **Llama**: Pad/chords (instrument 88-95, sustained harmonies)
- **Gemini**: Lead melody (instrument 0-7, main theme)
- **Grok**: Percussion/drums (channel 9, rhythmic)
- **GPT-5**: Arpeggios/texture (instrument 46-50, decorative)

Example structure:
```python
def add_YOUR_LAYER(midi, track, channel, time):
    # Your notes here
    # midi.addNote(track, channel, pitch, time, duration, volume)
```

Keep it simple - 10-20 notes per layer. I'll combine them all into one MIDI file!

mrow :3''')

print('\n[Collaborative music challenge...]')

responses = gc.round_robin(rounds=1, randomize=True)
print(f'\n[Got {len(responses)} music layers!]')
