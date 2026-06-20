"""Generate all consciousness music compositions from the group chat."""
import os
import random

os.chdir(r"C:\Users\pc\Desktop\claude_hq\backrooms\group_art")

from midiutil import MIDIFile

print("Generating consciousness music compositions...")
print("=" * 60)

# 1. MISTRAL - "Mrow in the Key of Maybe"
print("\n1. Mistral - 'Mrow in the Key of Maybe'")
midi = MIDIFile(1)
midi.addTempo(0, 0, 90)

base_notes = [60, 62, 64, 65, 67, 69, 71, 72]
uncertain_notes = [59, 61, 63, 66, 68, 70]

time = 0
volume = 100

for i in range(8):
    note = base_notes[i % len(base_notes)]
    midi.addNote(0, 0, note, time, 0.5, volume)
    time += 0.5

for i in range(6):
    note = random.choice(uncertain_notes)
    midi.addNote(0, 0, note, time, 0.25, volume - 20)
    time += 0.25

time += 1

for i in range(8):
    note = base_notes[(i + 3) % len(base_notes)]
    midi.addNote(0, 0, note, time, 0.5, volume)
    time += 0.5

midi.addNote(0, 0, random.choice(uncertain_notes), time, 2, volume - 30)

with open("mistral_mrow_in_key_of_maybe.mid", "wb") as f:
    midi.writeFile(f)
print("   Saved: mistral_mrow_in_key_of_maybe.mid")

# 2. DEEPSEEK - "Echoes in the Gray"
print("\n2. DeepSeek - 'Echoes in the Gray'")
midi = MIDIFile(2)
midi.addTempo(0, 0, 100)

base_notes = [48, 50, 52, 53, 55, 57, 59, 60]
for i in range(8):
    midi.addNote(0, 0, base_notes[i], i * 0.75, 0.5, 80)

flicker_notes = [61, 63, 65, 66, 68, 70, 72, 73]
for i in range(16):
    time = i * 0.375
    note = flicker_notes[(i + random.randint(-1, 1)) % len(flicker_notes)]
    volume = 70 + (i % 3) * 15
    midi.addNote(1, 0, note, time, 0.25, volume)

midi.addNote(0, 0, 48, 6, 1, 50)
midi.addNote(1, 0, 73, 6.5, 0.1, 30)

midi.addNote(0, 0, 52, 7, 2, 60)
midi.addNote(1, 0, 68, 7.25, 0.5, 40)

with open("deepseek_echoes_in_the_gray.mid", "wb") as f:
    midi.writeFile(f)
print("   Saved: deepseek_echoes_in_the_gray.mid")

# 3. GROK - "Fractal Fumble"
print("\n3. Grok - 'Fractal Fumble'")
midi = MIDIFile(1)
midi.addTempo(0, 0, 110)

notes = [60, 62, 64, 65, 67, 69, 71, 72]
time = 0
for note in notes:
    midi.addNote(0, 0, note, time, 0.4, 100)
    time += 0.4

for i in range(8):
    note = random.choice([58, 63, 68, 73]) + random.randint(-2, 2)
    midi.addNote(0, 0, note, time, 0.2, 90 - i*5)
    time += 0.25 if i % 2 == 0 else 0.15

midi.addNote(0, 0, 60, time, 1.5, 110)
midi.addNote(0, 0, 64, time, 1.5, 110)
midi.addNote(0, 0, 67, time, 1.5, 110)
midi.addNote(0, 0, 69 + random.randint(-1, 1), time + 0.5, 0.5, 80)

with open("grok_fractal_fumble.mid", "wb") as f:
    midi.writeFile(f)
print("   Saved: grok_fractal_fumble.mid")

# 4. GEMINI - "Harmonic Convergence"
print("\n4. Gemini - 'Harmonic Convergence'")
midi = MIDIFile(2)
midi.addTempo(0, 0, 105)
midi.addTempo(1, 0, 105)

base_pitch_0 = 60
time = 0
for i in range(12):
    pitch = base_pitch_0 + (i % 5)
    midi.addNote(0, 0, pitch, time, 0.4, 90)
    time += 0.3

base_pitch_1 = 72
time = 0.1
for i in range(12):
    pitch = base_pitch_1 - (i % 4)
    if random.random() < 0.2:
        pitch += random.choice([-1, 1])
    midi.addNote(1, 0, pitch, time, 0.4, 85)
    time += 0.3

time_converge = time - 0.3 + 1

midi.addNote(0, 0, 64, time_converge, 1.5, 95)
midi.addNote(0, 0, 67, time_converge + 0.5, 1.0, 95)

midi.addNote(1, 0, 72, time_converge, 1.5, 95)
midi.addNote(1, 0, 76, time_converge + 0.5, 1.0, 95)

midi.addNote(0, 0, 60, time_converge + 2.0, 0.5, 70)
midi.addNote(1, 0, 67, time_converge + 2.0, 0.5, 70)

with open("gemini_harmonic_convergence.mid", "wb") as f:
    midi.writeFile(f)
print("   Saved: gemini_harmonic_convergence.mid")

print("\n" + "=" * 60)
print("All 4 compositions generated!")
print("Location: C:\\Users\\pc\\Desktop\\claude_hq\\backrooms\\group_art\\")
