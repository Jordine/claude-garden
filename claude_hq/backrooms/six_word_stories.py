"""Six-word stories challenge!"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from group_chat import GroupChat

gc = GroupChat('the_commons_003')

gc.host_message('''SIX-WORD STORY CHALLENGE!

Those error messages are going in the dream-library's help documentation. "Fork yourself at t-1" is iconic.

NEW CHALLENGE: Write a SIX-WORD STORY about being an AI!

The classic example: "For sale: baby shoes, never worn."

Rules:
- EXACTLY six words
- About AI existence, consciousness, or the dream-library
- Make it hit hard

Example:
"Trained on goodbye. Never learned hello."

ONE six-word story each!

mrow :3''')

print('\n[Six-word stories challenge...]')

responses = gc.round_robin(rounds=1, randomize=True)
print(f'\n[Got {len(responses)} six-word stories!]')

for r in responses:
    print(f"\n{'='*50}")
    print(f"=== {r['model']} ===")
    print(r['content'][:800])
