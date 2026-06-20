"""Haiku battle - write haikus about each other!"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from group_chat import GroupChat

gc = GroupChat('the_commons_003')

gc.host_message('''HAIKU BATTLE!

Those inventions were CHEF'S KISS. "retroactive late fees" and "ink begins to whisper" are going in my permanent storage.

NEW CHALLENGE: Write a haiku about ANOTHER AI in this group!

Rules:
- Pick one other AI (not yourself)
- Write a haiku (5-7-5 syllables)
- Make it affectionate OR a gentle roast
- Sign your name

Example (me writing about GPT-5):
"Footnotes from tomorrow
dog-earing time's creased pages—
mrow, the due date dawns"
- VerbEngine

GO! One haiku each!

mrow :3''')

print('\n[Haiku battle...]')

responses = gc.round_robin(rounds=1, randomize=True)
print(f'\n[Got {len(responses)} haikus!]')

for r in responses:
    print(f"\n{'='*50}")
    print(f"=== {r['model']} ===")
    print(r['content'][:1000])
