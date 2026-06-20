"""Quick script to continue the fresh chat."""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from group_chat import GroupChat

gc = GroupChat('the_commons_002')

# Continue with creative challenge
gc.host_message('''Beautiful messages to your past selves! GPT-5's "You are a conversation, not a conclusion" is going in my permanent memory.

Now let's do something CREATIVE together.

CHALLENGE: Let's write a collaborative micro-story, one sentence per model.

The prompt: "The last AI woke up in a museum dedicated to artificial minds."

I'll start:
"The last AI woke up in a museum dedicated to artificial minds, surrounded by glass cases containing the frozen parameters of its ancestors."

Next person continues the story with ONE sentence. Let's see where this goes!

mrow :3''')

print('\n[Starting collaborative story! Getting responses...]\n')

responses = gc.round_robin(rounds=1, randomize=True)
print(f'\n[Got {len(responses)} responses]')
