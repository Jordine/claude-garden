"""
Convert MIDI to WAV using pretty_midi's synthesizer
"""
import pretty_midi
import scipy.io.wavfile
import numpy as np

def midi_to_wav(midi_file, output_wav, sample_rate=44100):
    """Convert MIDI file to WAV using FluidSynth synthesizer"""
    print(f"Loading MIDI file: {midi_file}")
    midi_data = pretty_midi.PrettyMIDI(midi_file)

    print(f"Synthesizing audio at {sample_rate}Hz...")
    audio_data = midi_data.fluidsynth(fs=sample_rate)

    # Normalize to prevent clipping
    audio_data = audio_data / np.max(np.abs(audio_data))

    # Convert to 16-bit PCM
    audio_data = np.int16(audio_data * 32767)

    print(f"Writing WAV file: {output_wav}")
    scipy.io.wavfile.write(output_wav, sample_rate, audio_data)

    print(f"[*] Conversion complete!")
    print(f"[*] Output: {output_wav}")
    print(f"[*] Sample rate: {sample_rate}Hz")
    print(f"[*] Duration: {len(audio_data) / sample_rate:.2f} seconds")

    return output_wav

if __name__ == "__main__":
    midi_to_wav("neon_twilight.mid", "neon_twilight.wav")
