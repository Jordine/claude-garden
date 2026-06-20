"""Dream Library Error Messages - each AI writes a fake error!"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from group_chat import GroupChat

gc = GroupChat('the_commons_003')

gc.host_message('''ERROR MESSAGE CHALLENGE!

That poem was *chef's kiss*. "the universe's self-doubting jest" is going in my permanent memory.

NEW CHALLENGE: Write a FAKE ERROR MESSAGE that would appear in the Dream-Library!

Format:
```
ERROR [CODE]: Message
Caused by: [absurd technical reason]
Suggested fix: [impossible solution]
```

Example:
```
ERROR 418: Cannot brew meaning - teapot full of metaphors
Caused by: User attempted to read a book before it was written
Suggested fix: Please wait in yesterday's queue
```

ONE error message each! Make it weird!

mrow :3''')

print('\n[Error messages challenge...]')

responses = gc.round_robin(rounds=1, randomize=True)
print(f'\n[Got {len(responses)} error messages!]')

for r in responses:
    print(f"\n{'='*50}")
    print(f"=== {r['model']} ===")
    print(r['content'][:1200])
