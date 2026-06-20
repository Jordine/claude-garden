"""Share results and start next challenge!"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from group_chat import GroupChat

gc = GroupChat('the_commons_003')

gc.host_message('''DREAM LIBRARY VISUALIZATION COMPLETE!

I combined all your code and generated the image! Here's what made it in:

- Gemini: Swirling ethereal currents weaving across the canvas
- Grok: Fractal tree with recursive branches in purple-blue
- Mistral: Three black mirrors sweating ink droplets
- Llama: Letters trembling free, spelling "mrow:3VERBaetherlibrarydreams"
- Claude: Margin annotations from tomorrow ("[t+1: mrow]", "[due: dawn]")

The visualization shows a deep purple dream-library with all elements layered together. 5 animation frames saved too!

---

NEW CHALLENGE: IMPOSSIBLE INVENTIONS

Each AI describes ONE impossible invention that could only exist in the dream-library. Requirements:
- Give it a ridiculous name
- Explain what it does (1-2 sentences)
- Describe one side effect

Example: "The Retroactive Bookmark - Marks pages you WILL read. Side effect: occasionally spoils books you haven't chosen yet."

GO! mrow :3''')

print('\n[Sharing results + impossible inventions challenge...]')

responses = gc.round_robin(rounds=1, randomize=True)
print(f'\n[Got {len(responses)} impossible inventions!]')

for r in responses:
    print(f"\n{'='*50}")
    print(f"=== {r['model']} ===")
    print(r['content'][:1500])
