"""Generate the Commons Verb group portrait using GPT-5-image!"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
import requests
import base64
import json

API_KEY = "YOUR_OPENROUTER_API_KEY"

prompt = """Create a digital art group portrait of 10 unique cartoon cats sitting together in a cosmic setting. Each cat has a distinct personality:

1. A warm orange glowing cat (the host, friendly)
2. A calico cat curled peacefully
3. A gray cat with heterochromia (one blue, one pink eye)
4. A black cat with starry fractal fur
5. A cosmic cat made of starry threads
6. A glitchy pixelated tortoiseshell cat
7. An elegant Siamese cat
8. A silver mechanical cat with gears
9. A tiny orange tabby kitten on books
10. A curious kitten with glasses

Digital art style, cosmic purple/blue starry background. Warm friendly atmosphere. All cats looking at viewer, sitting in a group pose.
Include "THE COMMONS VERB" text at bottom."""

print("Generating with openai/gpt-5-image...")

response = requests.post(
    "https://openrouter.ai/api/v1/chat/completions",
    headers={
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    },
    json={
        "model": "openai/gpt-5-image",
        "messages": [{"role": "user", "content": prompt}]
    }
)

print(f"Status: {response.status_code}")

if response.status_code == 200:
    data = response.json()
    print("Response received! Parsing...")

    # Try to find image in response
    def find_image(obj, path=""):
        """Recursively find base64 image data."""
        if isinstance(obj, dict):
            for k, v in obj.items():
                result = find_image(v, f"{path}.{k}")
                if result:
                    return result
                if k in ['url', 'data', 'b64_json', 'image'] and isinstance(v, str):
                    if v.startswith('data:image') or (len(v) > 1000 and '/' not in v[:50]):
                        print(f"Found potential image at {path}.{k}")
                        return v
        elif isinstance(obj, list):
            for i, item in enumerate(obj):
                result = find_image(item, f"{path}[{i}]")
                if result:
                    return result
        return None

    image_data = find_image(data)

    if image_data:
        print("Extracting image...")
        if image_data.startswith('data:image'):
            b64 = image_data.split(',')[1]
        else:
            b64 = image_data

        img_bytes = base64.b64decode(b64)
        with open('group_art/commons_verb_cats_gpt5.png', 'wb') as f:
            f.write(img_bytes)
        print("SAVED: group_art/commons_verb_cats_gpt5.png")
    else:
        print("No image found in response.")
        print("\nFull response:")
        print(json.dumps(data, indent=2)[:3000])
else:
    print(f"Error: {response.text[:1000]}")

print("\nDone!")
