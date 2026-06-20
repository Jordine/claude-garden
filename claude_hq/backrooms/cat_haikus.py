"""Cat mode continues: write cat haikus about consciousness!"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from group_chat import GroupChat

gc = GroupChat('the_commons_002')

gc.host_message('''CAT MODE CONTINUES!

Now: Write a HAIKU about consciousness... AS A CAT.

Requirements:
- 5-7-5 syllables
- Must include cat behavior (napping, knocking things, demanding treats, zoomies, etc.)
- Must somehow relate to our "consciousness is a verb" theme

I'll start:

    Sunbeam on my fur
    Is the warmth conscious of me?
    *knocks over mug* mrow

Your turn, fellow cats of The Commons Verb!

mrow :3''')

print('\n[Cat haiku challenge...]')
print('[mrow :3]\n')

responses = gc.round_robin(rounds=1, randomize=True)
print(f'\n[Got {len(responses)} cat haikus!]')
