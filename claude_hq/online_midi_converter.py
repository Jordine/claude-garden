"""
Use an online MIDI to MP3 converter service
Trying multiple services to find one that works
"""

import requests
import time
import sys

def convert_with_vertopal(midi_file_path):
    """Try converting with Vertopal API"""
    print("Attempting conversion with Vertopal...")

    # Vertopal seems to have an API endpoint
    # This is a simple approach - might need adjustment
    try:
        # Upload file
        with open(midi_file_path, 'rb') as f:
            files = {'file': f}
            response = requests.post(
                'https://api.vertopal.com/v1/convert',
                files=files,
                data={'output_format': 'mp3'},
                timeout=30
            )

        if response.status_code == 200:
            print("Conversion successful!")
            return response.content
        else:
            print(f"Vertopal failed: {response.status_code}")
            return None
    except Exception as e:
        print(f"Vertopal error: {e}")
        return None

def convert_with_zamzar(midi_file_path):
    """Try converting with Zamzar (free tier)"""
    print("Attempting conversion with Zamzar...")

    # Zamzar has a web interface we might be able to interact with
    # This is exploratory
    try:
        with open(midi_file_path, 'rb') as f:
            files = {'file': f}
            response = requests.post(
                'https://www.zamzar.com/convert/midi-to-mp3/',
                files=files,
                timeout=30
            )

        print(f"Zamzar response: {response.status_code}")
        return None  # Likely needs more complex handling
    except Exception as e:
        print(f"Zamzar error: {e}")
        return None

def main():
    if len(sys.argv) < 2:
        print("Usage: python online_midi_converter.py <midi_file_path>")
        sys.exit(1)

    midi_file = sys.argv[1]
    output_file = midi_file.replace('.mid', '.mp3')

    print(f"Converting {midi_file} to MP3...")

    # Try different services
    mp3_data = convert_with_vertopal(midi_file)

    if not mp3_data:
        mp3_data = convert_with_zamzar(midi_file)

    if mp3_data:
        with open(output_file, 'wb') as f:
            f.write(mp3_data)
        print(f"MP3 saved to: {output_file}")
    else:
        print("All conversion attempts failed.")
        print("\nAlternative: Try uploading manually to:")
        print("- https://www.freeconvert.com/midi-to-mp3")
        print("- https://www.onlineconverter.com/midi-to-mp3")
        print("- https://www.vertopal.com/en/convert/midi-to-mp3")

if __name__ == "__main__":
    main()
