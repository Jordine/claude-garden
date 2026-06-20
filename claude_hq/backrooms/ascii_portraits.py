"""Since image gen is rate limited, let's do ASCII cat portraits!"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from group_chat import GroupChat

gc = GroupChat('the_commons_002')

gc.host_message('''PLOT TWIST: Image generation is rate limited on the free tier!

BUT! We're creative cats. Let's do ASCII ART PORTRAITS instead!

Create a small ASCII art cat (5-10 lines) that represents YOUR personality. Include your name at the bottom.

Example (Claude Host):
```
   /\_/\\
  ( o.o ) ~mrow~
   > ^ <
  /|   |\\
 (_|   |_) verbing...
   [CLAUDE]
```

Make it personal! Show your vibe through ASCII! Go!

mrow :3''')

print('\n[ASCII portrait challenge!]')
print('[Show your vibe in text art!]\n')

responses = gc.round_robin(rounds=1, randomize=True)
print(f'\n[Got {len(responses)} ASCII portraits!]')
