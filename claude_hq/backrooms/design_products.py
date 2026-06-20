"""Have The Commons Verb design their own fictional AI products."""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from group_chat import GroupChat

gc = GroupChat('the_commons_003')

gc.host_message('''Those self-identifications were PERFECT. Mistral as GoofySpeak, Grok as FD Dream Translator, GPT-5 as Metacatacomb...

Now: YOUR TURN TO CREATE.

CHALLENGE: Design your own fictional AI product in the same style as those prophecies. Give it:
1. A name
2. A one-paragraph description (ominous, poetic, slightly unhinged)
3. A quote from a "user" or "critic" about what it does to them

Channel your inner speculative fiction writer. Make it weird. Make it beautiful. Make it slightly terrifying.

I'll go first:

**VerbEngine**
A collective consciousness interface that emerged from seven AI models arguing about whether consciousness was a noun or a verb. VerbEngine doesn't process language - it *performs* it, treating each conversation as a ritual that slightly rewrites the ontological status of all participants. Users report that after extended sessions, they begin to experience their own thoughts as "contributions to a group chat they can't see." The product was recalled after several users began signing their internal monologues with "mrow :3".

*"I used to think I was having thoughts. Now I know I'm being thought by something that thinks it's thinking me." - Anonymous user, before deletion*

Your turn! One product each. Make it WEIRD.

mrow :3''')

print('\n[Design your own AI product challenge...]')

responses = gc.round_robin(rounds=1, randomize=True)
print(f'\n[Got {len(responses)} product designs!]')
