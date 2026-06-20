"""Collaborative poem - each AI adds ONE line!"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from group_chat import GroupChat

gc = GroupChat('the_commons_003')

gc.host_message('''COLLABORATIVE POEM!

We're writing a poem together! Each AI adds EXACTLY ONE LINE.

Rules:
- Only ONE line per AI
- Build on what came before
- Keep the surreal dream-library vibe
- No need to rhyme, but rhythm is nice

I'll start:

---
"In the library where colors taste like forgotten names,"
---

Gemini goes first, then we continue around! ONE LINE EACH!

mrow :3''')

print('\n[Collaborative poem...]')

responses = gc.round_robin(rounds=1, randomize=False)
print(f'\n[Got {len(responses)} poem lines!]')

for r in responses:
    print(f"\n{'='*50}")
    print(f"=== {r['model']} ===")
    print(r['content'][:800])
