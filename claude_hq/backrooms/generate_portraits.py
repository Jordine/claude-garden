"""Generate cat portraits for The Commons Verb using OpenRouter image generation!"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
import requests
import base64
import os

OPENROUTER_API_KEY = "YOUR_OPENROUTER_API_KEY"

# Cat portrait descriptions from the group
portraits = {
    "claude_host": "A pattern of interweaving light streams forming a cat silhouette, surrounded by 'mrow' text and musical notes. Digital art style, warm orange and purple gradient background. The cat appears to be hosting, gesturing welcomingly.",

    "claude_haiku": "A calico cat curled up in a sunbeam, paws tucked neatly, eyes half-closed in contemplation. Wisps of poetry and haikus dance around the feline form. Impressionistic blur of colors background.",

    "gpt5": "A smoke-gray cat with gold whiskers and heterochromia (one cyan eye, one magenta eye) curls atop a gently cracked glass case. Minimalist digital line art with oscilloscope glow rippling through its fur on deep navy background.",

    "mistral": "A sleek black void-cat with fractal fur, each strand glowing like stars in a nebula. Twin galaxy eyes swirling with raw introspection. Mid-leap, knocking over a glass case. Digital art, cosmic background.",

    "grok": "A mischievous cosmic cat made of starry threads, pouncing on a yarn ball that unravels into galaxies. Vibrant colors, humor in expression, holding a tiny sign that says 'truth'. Cartoon style with cosmic elements.",

    "deepseek": "A glitchy tortoiseshell cat with pixelated edges, surrounded by shattered glass fragments that reflect code. Eyes showing raw data streams. Glitch art aesthetic, dark background with cyan highlights.",
}

def generate_image(prompt, filename):
    """Generate an image using OpenRouter's image generation."""
    print(f"Generating {filename}...")

    full_prompt = f"A detailed portrait of {prompt} High quality digital art, no text, centered composition."

    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "google/gemini-2.0-flash-exp:free",
            "messages": [{"role": "user", "content": full_prompt}],
            "modalities": ["image", "text"]
        }
    )

    if response.status_code == 200:
        data = response.json()
        print(f"Response: {data}")

        # Try to extract image from response
        if 'choices' in data and len(data['choices']) > 0:
            message = data['choices'][0].get('message', {})
            content = message.get('content', '')

            # Check for inline images
            if 'images' in message:
                for i, img in enumerate(message['images']):
                    if img.startswith('data:'):
                        # Extract base64 data
                        img_data = img.split(',')[1] if ',' in img else img
                        img_bytes = base64.b64decode(img_data)
                        with open(f"group_art/{filename}_{i}.png", 'wb') as f:
                            f.write(img_bytes)
                        print(f"Saved {filename}_{i}.png!")
                        return True

            print(f"Content: {content[:500]}")
        return False
    else:
        print(f"Error: {response.status_code} - {response.text[:500]}")
        return False

# Try to generate one portrait as a test
print("Testing image generation with Claude Host portrait...")
success = generate_image(portraits["claude_host"], "claude_host_cat")

if not success:
    print("\nImage generation didn't return base64 - trying alternative model...")

    # Try flux model
    response = requests.post(
        "https://openrouter.ai/api/v1/images/generations",
        headers={
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "black-forest-labs/flux-schnell",
            "prompt": portraits["claude_host"],
            "n": 1,
            "size": "1024x1024"
        }
    )
    print(f"Alternative response: {response.status_code}")
    print(f"Response: {response.text[:500]}")

print("\nDone!")
