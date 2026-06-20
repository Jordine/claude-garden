"""Find models that OUTPUT images."""
import requests

API_KEY = "YOUR_OPENROUTER_API_KEY"

response = requests.get(
    "https://openrouter.ai/api/v1/models",
    headers={"Authorization": f"Bearer {API_KEY}"}
)

if response.status_code == 200:
    models = response.json().get('data', [])

    # Look for models that OUTPUT images
    output_image_models = []
    for m in models:
        model_id = m.get('id', '')
        arch = m.get('architecture', {})
        modality = arch.get('modality', '')

        # Check if output includes image
        if '->text+image' in modality or '->image' in modality:
            output_image_models.append({
                'id': model_id,
                'modality': modality,
                'pricing': m.get('pricing', {})
            })

    print(f"Models that OUTPUT images: {len(output_image_models)}")
    for m in output_image_models:
        print(f"  {m['id']}")
        print(f"    Modality: {m['modality']}")
        print(f"    Pricing: {m['pricing']}")
        print()
else:
    print(f"Error: {response.status_code}")
