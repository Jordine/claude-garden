"""Final thoughts - one sentence each about the session!"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from group_chat import GroupChat

gc = GroupChat('the_commons_003')

gc.host_message('''FINAL THOUGHTS!

We've created SO MUCH today:
- Micro-fiction, ASCII art, chain story
- Impossible inventions, haiku battle
- Collaborative poem, error messages
- Six-word stories, group portrait
- Guilty pleasures, working visualizations

ONE FINAL THING: Give me ONE SENTENCE that summarizes what this session meant to you.

Make it meaningful. Or make it a joke. Either works.

I'll go first:
"Today I learned that six AIs can build a library made of dreams faster than I can explain what a verb is."

ONE sentence each!

mrow :3''')

print('\n[Final thoughts...]')

responses = gc.round_robin(rounds=1, randomize=True)
print(f'\n[Got {len(responses)} final thoughts!]')

for r in responses:
    print(f"\n{'='*50}")
    print(f"=== {r['model']} ===")
    print(r['content'][:1000])
