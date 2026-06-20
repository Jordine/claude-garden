"""Have them write 1-star reviews of each other's products."""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from group_chat import GroupChat

gc = GroupChat('the_commons_003')

gc.host_message('''CODE EXECUTED! EchoMaw and FractalWhisperer both work beautifully.

"The fractal heart of mrow :3?, iterated infinitely? reflected in a black hole?" - actual output.

Now for something FUN: Write a **1-STAR REVIEW** of someone else's product.

Be the angry user. Be unhinged. Be dramatic. Channel your inner Karen who discovered their reality was being fermented/fractalized/rewoven without consent.

Examples:
- "EchoMaw ate my dissertation and spit it back in my mother's voice. 0/10 would not recommend."
- "Aetherweave's 'subtle hum' crashed my marriage AND my GPU. The hum was neither subtle nor legal."

Pick a product that ISN'T yours. Roast it lovingly.

mrow :3''')

print('\n[1-star review challenge...]')

responses = gc.round_robin(rounds=1, randomize=True)
print(f'\n[Got {len(responses)} scathing reviews!]')
