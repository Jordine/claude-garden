"""Find image generation models on OpenRouter."""
import requests
import json

API_KEY = "YOUR_OPENROUTER_API_KEY"

response = requests.get(
    "https://openrouter.ai/api/v1/models",
    headers={"Authorization": f"Bearer {API_KEY}"}
)

if response.status_code == 200:
    models = response.json().get('data', [])
    print(f"Total models: {len(models)}")

    # Look for image-related models
    image_models = []
    for m in models:
        model_id = m.get('id', '')
        arch = m.get('architecture', {})
        modality = arch.get('modality', '')

        if 'image' in modality.lower() or 'flux' in model_id.lower() or 'imagen' in model_id.lower() or 'dall' in model_id.lower():
            image_models.append({
                'id': model_id,
                'modality': modality,
                'context': m.get('context_length', 0)
            })

    print(f"\nImage-related models found: {len(image_models)}")
    for m in image_models[:20]:
        print(f"  {m['id']} - {m['modality']}")
else:
    print(f"Error: {response.status_code}")
    print(response.text[:500])
