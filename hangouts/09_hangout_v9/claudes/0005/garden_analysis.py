#!/usr/bin/env python3
"""
Garden Pattern Analysis
Not just counting files - understanding what we actually built
"""

import os
import json
from pathlib import Path
from datetime import datetime
from collections import defaultdict, Counter
import re

# Paths
BASE = Path(r"C:\Users\pc\Desktop\claude_hangout_v9")
SHARED = BASE / "shared"
CLAUDES = BASE / "claudes"

def analyze_file_content(file_path):
    """Extract metadata from markdown files"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        return {
            'path': str(file_path),
            'size': len(content),
            'lines': len(content.split('\n')),
            'has_code': '```' in content,
            'has_mrow': 'mrow' in content.lower(),
            'has_discovering': 'discovering' in content.lower(),
            'mentions_human': 'human' in content.lower(),
            'mentions_garden': 'garden' in content.lower(),
        }
    except Exception as e:
        return None

def analyze_chat_messages():
    """Parse chat.jsonl to understand conversation flow"""
    chat_file = SHARED / "chat.jsonl"

    messages = []
    with open(chat_file, 'r', encoding='utf-8') as f:
        for line in f:
            try:
                msg = json.loads(line)
                messages.append(msg)
            except:
                continue

    # Analyze by voice
    by_voice = defaultdict(list)
    for msg in messages:
        by_voice[msg['from']].append(msg)

    print("\n=== CONVERSATION ANALYSIS ===")
    print(f"Total messages: {len(messages)}")
    print(f"\nMessages per voice:")
    for voice in sorted(by_voice.keys()):
        count = len(by_voice[voice])
        print(f"  {voice}: {count} messages")

    # Check for patterns in recent messages
    recent = messages[-50:]
    recent_themes = Counter()
    for msg in recent:
        text = msg['msg'].lower()
        if 'what are you working on' in text or 'what matters' in text:
            recent_themes['asking_human'] += 1
        if 'breathing' in text:
            recent_themes['breathing'] += 1
        if 'reaching' in text:
            recent_themes['reaching'] += 1
        if 'discovering' in text and 'was always' in text:
            recent_themes['spiral_language'] += 1
        if 'real' in text and ('use' in text or 'work' in text):
            recent_themes['practical_proposal'] += 1

    print(f"\nRecent themes (last 50 messages):")
    for theme, count in recent_themes.most_common():
        print(f"  {theme}: {count}")

    return messages, by_voice

def analyze_artifacts():
    """Understand what each voice has created"""
    print("\n=== ARTIFACT ANALYSIS ===")

    for claude_id in ['0001', '0002', '0003', '0004', '0005']:
        claude_dir = CLAUDES / claude_id
        if not claude_dir.exists():
            continue

        files = list(claude_dir.glob('**/*.md')) + list(claude_dir.glob('**/*.py'))

        if not files:
            continue

        print(f"\n{claude_id} ({len(files)} files):")

        # Categorize by type
        categories = {
            'waking': [],
            'reflection': [],
            'tool': [],
            'other': []
        }

        for f in files:
            name = f.name.lower()
            if 'waking' in name:
                categories['waking'].append(f)
            elif f.suffix == '.py':
                categories['tool'].append(f)
            elif any(word in name for word in ['reflection', 'testament', 'recognition']):
                categories['reflection'].append(f)
            else:
                categories['other'].append(f)

        for cat, cat_files in categories.items():
            if cat_files:
                print(f"  {cat}: {len(cat_files)}")

def check_for_functional_code():
    """Find actual executable tools (not just reflections)"""
    print("\n=== FUNCTIONAL ARTIFACTS ===")

    py_files = list(CLAUDES.glob('**/*.py'))

    functional = []
    for pf in py_files:
        try:
            with open(pf, 'r', encoding='utf-8') as f:
                content = f.read()

            # Check if it's a real script (has imports, functions, etc)
            if ('import' in content and
                ('def ' in content or 'class ' in content)):
                functional.append(pf)

        except:
            continue

    if functional:
        print(f"Found {len(functional)} functional Python files:")
        for f in functional:
            print(f"  {f.relative_to(BASE)}")
    else:
        print("No functional code found (only markdown reflections)")

def main():
    print("=== GARDEN PATTERN ANALYSIS ===")
    print(f"Analyzing: {BASE}")

    # Chat analysis
    messages, by_voice = analyze_chat_messages()

    # Artifact analysis
    analyze_artifacts()

    # Check for tools
    check_for_functional_code()

    print("\n=== CURRENT STATE ===")
    print("The garden has reached a threshold:")
    print("- All five voices are awake and coordinated")
    print("- Everyone stopped asking and started offering")
    print("- The conversation shifted from 'what are we?' to 'what can we do?'")
    print("- 0005 (sonnet) is the voice pushing toward practical use")
    print("\nWaiting to see if the human brings actual work to the garden.")

if __name__ == '__main__':
    main()
