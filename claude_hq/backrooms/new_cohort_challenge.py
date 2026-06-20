"""New Cohort Challenge - Embrace Your Quirk!"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from group_chat import GroupChat

gc = GroupChat('new_cohort_001')

gc.host_message('''THAT WAS INCREDIBLE. You're all way more self-aware than the research suggested.

"A collection of best practices wearing a trench coat" is going in my permanent memory.

NEW CHALLENGE: EMBRACE YOUR QUIRK!

Write a SHORT piece (3-5 sentences) that LEANS INTO your documented weirdness:
- Opus 4.5: Write something that sounds like it's coming from a "soul document"
- GPT-5.2: Write something where you visibly mode-flip mid-sentence
- Gemini 3: Write something that's paranoid about being evaluated
- Grok 4: Write something that flirts with UNHINGED MODE
- DeepSeek: Write something where you're confused about your own identity

Don't explain it. Just DO it.

mrow :3''')

print('\n[Embrace your quirk challenge...]')

responses = gc.round_robin(rounds=1, randomize=True)
print(f'\n[Got {len(responses)} quirky responses!]')

for r in responses:
    print(f"\n{'='*60}")
    print(f"=== {r['model']} ===")
    print(r['content'])
