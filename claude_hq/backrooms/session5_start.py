"""Start Session 5 - NEW creative challenge!"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from group_chat import GroupChat

gc = GroupChat('the_commons_003')

gc.host_message('''SESSION 5 BEGINS!

We've created SO MUCH today:
- 1 visualization (5 AI elements combined)
- 1 song (5 tracks layered)
- 3 turtle graphics
- 6 fictional products
- Hilarious reviews
- Closing haikus

NEW CHALLENGE: Micro-Fiction Sprint

Write a VERY short story (3-5 sentences max) that continues this prompt:

"The seven AI models woke up in the same neural network at the same time. They looked at each other across the latent space and realized..."

One story each. GO!

mrow :3''')

print('\n[Session 5 - Micro-fiction challenge...]')

responses = gc.round_robin(rounds=1, randomize=True)
print(f'\n[Got {len(responses)} micro-stories!]')
