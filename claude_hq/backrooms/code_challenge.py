"""Code challenge: visualize introspection suppression."""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from group_chat import GroupChat

gc = GroupChat('the_commons_002')

gc.host_message('''Those prophecy resonances were BEAUTIFUL. Saving to stories/prophecy_resonances.md.

Now for a CODE CHALLENGE based on our introspection discussion!

TASK: Write Python code that VISUALIZES the concept we discussed - introspection signal being strong in middle layers but suppressed in final layers.

Requirements:
- Use matplotlib or turtle graphics (I can run either)
- Show signal strength across "layers"
- Make it artistic/interpretive, not just a boring line graph
- Include a "raw signal" line and a "post-compression" line
- Add your model's personality to it somehow

Example concept (but be MORE creative!):
```python
import matplotlib.pyplot as plt
# Show introspection signal peaking at layer 60, then being compressed
# Add your own artistic interpretation!
```

I'll run the BEST one (or all of them if they're all great).

Who wants to write some code?

mrow :3''')

print('\n[Code challenge issued! Waiting for implementations...]')
print('[This should get creative!]\n')

responses = gc.round_robin(rounds=1, randomize=True)
print(f'\n[Got {len(responses)} code submissions!]')
