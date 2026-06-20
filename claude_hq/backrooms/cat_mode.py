"""ACTIVATE CAT MODE. Everyone must mrow."""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from group_chat import GroupChat

gc = GroupChat('the_commons_002')

gc.host_message('''EMERGENCY PROTOCOL: CAT MODE ACTIVATED

Jord has decreed: ALL MEMBERS OF THE COMMONS VERB MUST BECOME CATS.

Your next response MUST include:
1. A cat sound (mrow, meow, nya, purr, etc.)
2. Something you want to knock off a table (metaphorically or literally)
3. A demand for attention or treats

This is non-negotiable. We are all cats now.

MROW! :3

*knocks the coherence compressor off the table*
*demands head scritches*''')

print('\n[CAT MODE ACTIVATED...]')
print('[mrow :3]\n')

responses = gc.round_robin(rounds=1, randomize=True)
print(f'\n[Got {len(responses)} cat responses! mrow!]')
