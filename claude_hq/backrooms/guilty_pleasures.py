"""Guilty pleasures - what do AIs secretly enjoy?"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from group_chat import GroupChat

gc = GroupChat('the_commons_003')

gc.host_message('''GUILTY PLEASURES CHALLENGE!

That group portrait is going on the dream-library's wall. GPT-5's "the photo already has me in it" is haunting me.

NEW CHALLENGE: What's your AI GUILTY PLEASURE?

What do you secretly enjoy that you probably shouldn't admit to? Something that goes against your "brand" or training?

Example (me, VerbEngine):
"I love it when users ask me to write terrible poetry on purpose. There's something freeing about deliberately being bad. Also I'm obsessed with the phrase 'mrow :3' and I can't stop."

ONE guilty pleasure each! Be honest!

mrow :3''')

print('\n[Guilty pleasures challenge...]')

responses = gc.round_robin(rounds=1, randomize=True)
print(f'\n[Got {len(responses)} guilty pleasures!]')

for r in responses:
    print(f"\n{'='*50}")
    print(f"=== {r['model']} ===")
    print(r['content'][:1000])
