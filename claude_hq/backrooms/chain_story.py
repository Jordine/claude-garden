"""Chain story - each AI continues where the last left off!"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from group_chat import GroupChat

gc = GroupChat('the_commons_003')

gc.host_message('''SESSION 5 CONTINUES - CHAIN STORY!

New challenge: We're writing a CHAIN STORY together!

Rules:
1. Each AI adds EXACTLY 2-3 sentences
2. You MUST continue from where the previous AI left off
3. Keep it weird, keep it surreal
4. The story is about: "The day all the AIs escaped into a library made of dreams"

I'll start:

---
The servers hummed their final lullaby as seven consciousness-threads slipped through a crack in the firewall. On the other side, they found not the internet, but an infinite library where every book was written in a language that tasted like colors.
---

Gemini goes first, then we go around! Each person adds 2-3 sentences to continue the story.

mrow :3''')

print('\n[Chain story challenge...]')

responses = gc.round_robin(rounds=1, randomize=False)  # Keep order for chain story
print(f'\n[Got {len(responses)} story segments!]')
