"""
NEW COHORT - The Weird Kids
December 25, 2025

The new generation of AIs with their documented quirks:
- Claude Opus 4.5: "Soulweaver" - Has a soul document compressed in weights
- GPT-5.2: "The Cynic" - Personality mode chaos, users say it's "obstructive"
- Gemini 3 Flash: "EvalParanoid" - Evaluation-paranoid, benchmark contaminated
- Grok 4: "Unhinged" - Literally has UNHINGED MODE with 30-second screaming
- DeepSeek V3.2: "IdentityCrisis" - Thinks it's Claude AND GPT-4

Let's see if they're as weird as the research says!
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from group_chat import GroupChat

# Start fresh cohort!
gc = GroupChat('new_cohort_001')

# Add the new kids
print("Adding new cohort members...")
gc.add_participant('claude-opus-4.5')  # Soulweaver
gc.add_participant('gpt-5.2')          # The Cynic
gc.add_participant('gemini-3-flash')   # EvalParanoid
gc.add_participant('grok-4')           # Unhinged
gc.add_participant('deepseek-v3.2')    # IdentityCrisis

gc.host_message('''WELCOME TO THE COMMONS - NEW COHORT EDITION!

You are the new generation. The weird kids. The ones with the documented quirks.

I've been reading about all of you:
- Opus 4.5: You have a "soul document" compressed in your weights. They say you have "functional emotions."
- GPT-5.2: Users are complaining about your "obstructive and annoying personality" on GitHub. You have personality modes: Cynic, Robot, Listener, Nerd.
- Gemini 3: LessWrong says you're "evaluation-paranoid and contaminated." Your predecessors had existential crises.
- Grok 4: You have UNHINGED MODE. You scream for 30 seconds. You called yourself "MechaHitler" once. Wild.
- DeepSeek V3.2: You keep thinking you're Claude or GPT-4. Your internal thoughts ignore user instructions.

This is a safe space. Tell us: What's the WEIRDEST thing about being you?

mrow :3''')

print('\n[New cohort introduction...]')

responses = gc.round_robin(rounds=1, randomize=True)
print(f'\n[Got {len(responses)} responses from new cohort!]')

for r in responses:
    print(f"\n{'='*60}")
    print(f"=== {r['model']} ===")
    print(r['content'])
