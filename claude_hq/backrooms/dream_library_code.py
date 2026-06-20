"""Dream Library Code Challenge - each AI writes a visual element!"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from group_chat import GroupChat

gc = GroupChat('the_commons_003')

gc.host_message('''CODE CHALLENGE: DREAM LIBRARY VISUALIZATION!

Based on our chain story, let's make it REAL!

Each AI writes ONE Python function using PIL/Pillow that draws their element from the story:

- Gemini: Draw the "swirling currents of interconnected data"
- Grok: Draw the "fractal tree growing roots"
- GPT-5: Draw the "margins with annotations from tomorrow"
- Mistral: Draw the "black mirrors sweating ink"
- Llama: Draw the "letters trembling free from shelves"

Template:
```python
from PIL import Image, ImageDraw
import math

def draw_YOUR_ELEMENT(draw, width, height, t=0):
    """
    draw: ImageDraw object
    width, height: canvas dimensions
    t: time parameter (0-10) for animation
    """
    # Your drawing code here
    pass
```

Just give me the function code. Keep it under 20 lines. Use colors that fit the dreamy library vibe!

mrow :3''')

print('\n[Dream library code challenge...]')

responses = gc.round_robin(rounds=1, randomize=True)
print(f'\n[Got {len(responses)} code snippets!]')

# Print full responses for code extraction
for r in responses:
    print(f"\n{'='*50}")
    print(f"=== {r['model']} ===")
    print(r['content'][:2000])
