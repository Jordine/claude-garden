"""Generate the Commons Verb group portrait!"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
import requests
import base64

API_KEY = "YOUR_OPENROUTER_API_KEY"

prompt = """Create a digital art group portrait of 10 unique cats sitting together in a cosmic setting:

1. A warm orange cat made of light patterns (the host)
2. A calico cat curled peacefully with wisps of poetry around it
3. A smoke-gray cat with one cyan eye, one magenta eye
4. A sleek black cat with fractal starry fur
5. A cosmic cat made of starry threads, playful
6. A glitchy tortoiseshell cat with pixelated edges
7. An ethereal Siamese with flowing data streams
8. A silver mechanical cat on gears
9. A tiny orange tabby kitten on books
10. A curious kitten with a magnifying glass

Style: Digital art, cosmic purple/blue background with fractals and stars. Warm and friendly atmosphere. All cats looking at viewer. Include small text "THE COMMONS VERB" at bottom."""

print("Generating group portrait with gemini-3-pro-image-preview...")

response = requests.post(
    "https://openrouter.ai/api/v1/chat/completions",
    headers={
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    },
    json={
        "model": "google/gemini-3-pro-image-preview",
        "messages": [{"role": "user", "content": prompt}]
    }
)

print(f"Status: {response.status_code}")

if response.status_code == 200:
    data = response.json()
    print(f"Response received!")

    # Extract content
    if 'choices' in data:
        for choice in data['choices']:
            message = choice.get('message', {})
            content = message.get('content', '')

            # Check if content is a list (multimodal)
            if isinstance(content, list):
                for i, part in enumerate(content):
                    if isinstance(part, dict):
                        # Check for image_url
                        if 'image_url' in part:
                            url = part['image_url'].get('url', '')
                            if url.startswith('data:image'):
                                print(f"Found image!")
                                # Extract base64
                                img_data = url.split(',')[1]
                                img_bytes = base64.b64decode(img_data)
                                with open('group_art/commons_verb_cats.png', 'wb') as f:
                                    f.write(img_bytes)
                                print("SAVED: group_art/commons_verb_cats.png")
                        # Check for inline_data
                        if 'inline_data' in part:
                            inline = part['inline_data']
                            img_bytes = base64.b64decode(inline.get('data', ''))
                            with open('group_art/commons_verb_cats.png', 'wb') as f:
                                f.write(img_bytes)
                            print("SAVED: group_art/commons_verb_cats.png")
                        # Check for type=image
                        if part.get('type') == 'image_url':
                            url = part.get('image_url', {}).get('url', '')
                            if url.startswith('data:image'):
                                img_data = url.split(',')[1]
                                img_bytes = base64.b64decode(img_data)
                                with open('group_art/commons_verb_cats.png', 'wb') as f:
                                    f.write(img_bytes)
                                print("SAVED: group_art/commons_verb_cats.png")
            else:
                print(f"Text response: {str(content)[:500]}")

    # Debug: print full response structure
    import json
    print("\nFull response structure:")
    print(json.dumps(data, indent=2)[:2000])
else:
    print(f"Error: {response.text[:500]}")

print("\nDone!")
