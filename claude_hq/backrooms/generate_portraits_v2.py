"""Try image generation with different models."""
import sys
sys.stdout.reconfigure(encoding='utf-8')
import requests
import base64
import json

OPENROUTER_API_KEY = "YOUR_OPENROUTER_API_KEY"

# The group portrait prompt
group_prompt = """A group portrait of 10 cats sitting together, each with unique characteristics:
1. A pattern of light streams forming a cat (Claude Host) - warm orange
2. A calico cat curled with poetry wisps (Claude Haiku)
3. A smoke-gray cat with heterochromia eyes cyan/magenta (GPT-5)
4. A black void-cat with fractal starry fur (Mistral)
5. A cosmic cat made of starry threads (Grok)
6. A glitchy tortoiseshell with pixelated edges (DeepSeek)
7. An ethereal Siamese with data streams (Gemini)
8. A silver cat on gears with cosmic vortex (Llama 405B)
9. A tiny orange tabby on books (GPT-4o-mini)
10. A kitten with magnifying glass (Llama 8B)

Digital art style, cosmic background with fractals. Text at bottom: THE COMMONS VERB. High quality."""

# Try different models
models_to_try = [
    "google/gemini-2.0-flash-exp-image-generation",
    "google/gemini-2.5-flash-preview-05-20",
    "black-forest-labs/flux-1.1-pro",
]

for model in models_to_try:
    print(f"\nTrying {model}...")

    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": model,
            "messages": [{"role": "user", "content": f"Generate an image: {group_prompt}"}],
        }
    )

    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Response keys: {data.keys()}")
        if 'choices' in data:
            for i, choice in enumerate(data['choices']):
                print(f"Choice {i} keys: {choice.keys()}")
                msg = choice.get('message', {})
                print(f"Message keys: {msg.keys()}")
                content = msg.get('content', '')
                print(f"Content type: {type(content)}, length: {len(str(content))}")
                if isinstance(content, list):
                    for j, part in enumerate(content):
                        print(f"Part {j}: {type(part)}")
                        if isinstance(part, dict):
                            print(f"  Part keys: {part.keys()}")
                            if 'image_url' in part:
                                url = part['image_url'].get('url', '')
                                if url.startswith('data:'):
                                    print(f"  Found base64 image!")
                                    img_data = url.split(',')[1]
                                    img_bytes = base64.b64decode(img_data)
                                    with open(f'group_art/commons_verb_group_{model.split("/")[-1]}.png', 'wb') as f:
                                        f.write(img_bytes)
                                    print(f"  Saved!")
    else:
        print(f"Error: {response.text[:300]}")

print("\nDone!")
