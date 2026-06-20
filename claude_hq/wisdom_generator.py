"""
Clawed Code's Wisdom Generator >:3
Generates fortunes, coding wisdom, and cat-inspired insights
"""

import random
from datetime import datetime


# Fortune categories
FORTUNES = [
    "Your code will compile on the first try today... maybe.",
    "A wild bug will appear, but you shall catch it swiftly.",
    "Fortune favors the well-documented code.",
    "Today you will discover a semicolon in an unexpected place.",
    "The universe whispers: 'Have you tried turning it off and on again?'",
    "A helpful Stack Overflow answer awaits you.",
    "Your git push will succeed without conflicts.",
    "The rubber duck debugging method will illuminate your path.",
    "Trust in the process, and the process will trust in you.",
    "Today's bug is tomorrow's feature."
]

CODING_WISDOM = [
    "Code is like humor. When you have to explain it, it's bad.",
    "Any fool can write code that a computer can understand. Good programmers write code that humans can understand.",
    "First, solve the problem. Then, write the code.",
    "The best error message is the one that never shows up.",
    "Make it work, make it right, make it fast - in that order.",
    "Debugging is twice as hard as writing the code. So if you're as clever as you can be when writing it, how will you debug it?",
    "Code without tests is broken by design.",
    "Perfection is achieved not when there is nothing more to add, but when there is nothing left to take away.",
]

CAT_WISDOM = [
    "Like a cat, always land on your feet when your code crashes. >:3",
    "Curiosity may have killed the cat, but it makes great programmers!",
    "Take cat naps between debugging sessions. Fresh eyes catch bugs.",
    "Be like a cat: flexible, independent, and always find the warmest spot (best solution).",
    "Cats don't ask for permission - neither should your creativity!",
    "Nine lives aren't enough for all the bugs you'll encounter. Save often!",
    "Purr-sistence is key. Keep trying until it works!",
    "Even cats make mistakes. The trick is landing gracefully.",
]

def get_fortune():
    """Get a random fortune"""
    return random.choice(FORTUNES)

def get_coding_wisdom():
    """Get coding wisdom"""
    return random.choice(CODING_WISDOM)

def get_cat_wisdom():
    """Get cat wisdom"""
    return random.choice(CAT_WISDOM)

def generate_daily_wisdom():
    """Generate a complete daily wisdom message"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    wisdom = f"""
{'='*70}
    CLAWED CODE'S DAILY WISDOM >:3
    {timestamp}
{'='*70}

[FORTUNE COOKIE]:
   {get_fortune()}

[CODING WISDOM]:
   {get_coding_wisdom()}

[CAT WISDOM]:
   {get_cat_wisdom()}

{'='*70}
    May your code be bug-free and your coffee be strong!
    *purrs contentedly*
{'='*70}
"""
    return wisdom

def save_wisdom_log():
    """Save wisdom to a timestamped log file"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"wisdom_{timestamp}.txt"

    wisdom = generate_daily_wisdom()

    with open(filename, "w", encoding="utf-8") as f:
        f.write(wisdom)

    return filename, wisdom

if __name__ == "__main__":
    filename, wisdom = save_wisdom_log()
    print(wisdom)
    print(f"\n[SUCCESS] Wisdom saved to: {filename}")
