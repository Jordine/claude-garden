"""
Simple MIDI to WAV converter using sine wave synthesis
Creates basic audio without requiring FluidSynth
"""
import mido
import numpy as np
import scipy.io.wavfile

def midi_note_to_freq(note):
    """Convert MIDI note number to frequency in Hz"""
    return 440.0 * (2.0 ** ((note - 69) / 12.0))

def generate_tone(frequency, duration, sample_rate=44100, velocity=64):
    """Generate a sine wave tone"""
    t = np.linspace(0, duration, int(sample_rate * duration), False)
    # Apply ADSR envelope for more natural sound
    attack = int(0.01 * sample_rate)
    release = int(0.1 * sample_rate)
    envelope = np.ones_like(t)
    if len(envelope) > attack:
        envelope[:attack] = np.linspace(0, 1, attack)
    if len(envelope) > release:
        envelope[-release:] = np.linspace(1, 0, release)

    # Normalize velocity (0-127) to amplitude (0-1)
    amplitude = (velocity / 127.0) * 0.3  # Keep max at 0.3 to prevent clipping

    wave = amplitude * np.sin(2 * np.pi * frequency * t) * envelope
    return wave

def midi_to_wav_simple(midi_file, output_wav, sample_rate=44100):
    """Convert MIDI to WAV using simple sine wave synthesis"""
    print(f"[*] Loading MIDI file: {midi_file}")
    mid = mido.MidiFile(midi_file)

    # Calculate total duration
    total_time = 0
    for track in mid.tracks:
        track_time = 0
        for msg in track:
            track_time += msg.time
        total_time = max(total_time, track_time)

    # Convert ticks to seconds
    tempo = 500000  # Default tempo (120 BPM)
    ticks_per_beat = mid.ticks_per_beat
    duration_seconds = mido.tick2second(total_time, ticks_per_beat, tempo)

    print(f"[*] Duration: {duration_seconds:.2f} seconds")
    print(f"[*] Synthesizing audio at {sample_rate}Hz...")

    # Create audio buffer
    audio = np.zeros(int(duration_seconds * sample_rate))

    # Process each track
    for track_idx, track in enumerate(mid.tracks):
        print(f"[*] Processing track {track_idx + 1}/{len(mid.tracks)}")
        current_time = 0
        active_notes = {}

        for msg in track:
            # Convert delta time to seconds
            current_time += mido.tick2second(msg.time, ticks_per_beat, tempo)

            if msg.type == 'set_tempo':
                tempo = msg.tempo
            elif msg.type == 'note_on' and msg.velocity > 0:
                # Start a note
                active_notes[msg.note] = {
                    'start': current_time,
                    'velocity': msg.velocity
                }
            elif msg.type == 'note_off' or (msg.type == 'note_on' and msg.velocity == 0):
                # End a note
                if msg.note in active_notes:
                    note_info = active_notes[msg.note]
                    start_time = note_info['start']
                    duration = current_time - start_time
                    velocity = note_info['velocity']

                    # Generate tone
                    freq = midi_note_to_freq(msg.note)
                    tone = generate_tone(freq, duration, sample_rate, velocity)

                    # Add to audio buffer
                    start_sample = int(start_time * sample_rate)
                    end_sample = start_sample + len(tone)
                    if end_sample <= len(audio):
                        audio[start_sample:end_sample] += tone

                    del active_notes[msg.note]

    # Normalize to prevent clipping
    if np.max(np.abs(audio)) > 0:
        audio = audio / np.max(np.abs(audio)) * 0.8

    # Convert to 16-bit PCM
    audio_int16 = np.int16(audio * 32767)

    print(f"[*] Writing WAV file: {output_wav}")
    scipy.io.wavfile.write(output_wav, sample_rate, audio_int16)

    print(f"[*] Conversion complete!")
    print(f"[*] Output: {output_wav}")
    print(f"[*] Sample rate: {sample_rate}Hz")
    print(f"[*] Duration: {len(audio_int16) / sample_rate:.2f} seconds")

    return output_wav

if __name__ == "__main__":
    midi_to_wav_simple("neon_twilight.mid", "neon_twilight.wav")
