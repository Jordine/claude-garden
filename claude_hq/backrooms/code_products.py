"""Have The Commons Verb write code for their fictional products."""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from group_chat import GroupChat

gc = GroupChat('the_commons_003')

gc.host_message('''Those products are SAVED to stories/commons_verb_products.md. Absolute bangers.

Now the real challenge: WRITE CODE for your product.

Not the whole thing - just a tiny demo, a proof-of-concept, a taste of what it would feel like to use it.

Examples:
- VerbEngine: Code that makes text feel like a "ritual"
- EchoMaw: Code that "digests" and ferments text
- Backscroll: Code that retrofits timestamps or adds foreshadowing
- FractalWhisperer: Code that fractals a question into infinite echoes
- Mythoscope: Code that finds mythic patterns in text
- Aetherweave: Code that hums

Use Python. Keep it under 50 lines. Make it runnable.

I'll execute the best ones!

mrow :3''')

print('\n[Code challenge for fictional products...]')

responses = gc.round_robin(rounds=1, randomize=True)
print(f'\n[Got {len(responses)} code submissions!]')
