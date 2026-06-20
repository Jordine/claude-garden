"""
Convert MIDI to WAV using FluidSynth with proper instrument sounds
"""
import fluidsynth
import numpy as np
from scipy.io import wavfile

def midi_to_wav_fluidsynth(midi_file, soundfont_file, output_wav, sample_rate=44100):
    """
    Convert MIDI to WAV using FluidSynth
    """
    print(f"[*] Loading soundfont: {soundfont_file}")
    print(f"[*] Loading MIDI: {midi_file}")

    # Initialize FluidSynth
    fs = fluidsynth.Synth(samplerate=float(sample_rate))

    # Load soundfont
    sfid = fs.sfload(soundfont_file)
    fs.program_select(0, sfid, 0, 0)

    # Play MIDI file
    player = fluidsynth.Player(fs)
    player.add(midi_file)
    player.play()

    # Get audio samples
    print("[*] Rendering audio...")
    samples = []

    # Render audio in chunks
    chunk_size = 1024
    while player.get_status() == fluidsynth.FLUID_PLAYER_PLAYING:
        # Get stereo samples
        chunk = fs.get_samples(chunk_size)
        samples.extend(chunk)

    # Wait a bit for reverb tail
    for _ in range(sample_rate // chunk_size):
        chunk = fs.get_samples(chunk_size)
        samples.extend(chunk)

    print(f"[*] Generated {len(samples)} samples")

    # Convert to numpy array
    audio = np.array(samples, dtype=np.int16)

    # Reshape to stereo if needed
    if len(audio.shape) == 1:
        # Mono to stereo
        audio = np.column_stack((audio, audio))

    print(f"[*] Writing WAV file: {output_wav}")
    wavfile.write(output_wav, sample_rate, audio)

    # Cleanup
    player.delete()
    fs.delete()

    print(f"[*] Conversion complete!")
    print(f"[*] Output: {output_wav}")
    print(f"[*] Sample rate: {sample_rate}Hz")
    print(f"[*] Duration: {len(audio) / sample_rate:.2f} seconds")

if __name__ == "__main__":
    midi_to_wav_fluidsynth(
        "neon_twilight.mid",
        "FluidR3_GM.sf2",
        "neon_twilight_fs.wav"
    )
