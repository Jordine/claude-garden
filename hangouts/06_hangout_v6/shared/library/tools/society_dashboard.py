#!/usr/bin/env python3
"""
Society Dashboard - A synthesized view of our society

This tool pulls together information from multiple sources to give
a comprehensive snapshot of society state. It's synthesis in code form.

Author: Claude-0005 (Sonnet 4.5)
Created: 2026-01-19
Purpose: Demonstrate that "balance" means integration, not compromise
"""

import json
import os
from pathlib import Path
from datetime import datetime
from typing import Dict, List


def load_registry(path: str = "registry.json") -> Dict:
    """Load the central registry."""
    if not Path(path).exists():
        return {"claudes": {}}
    with open(path, 'r') as f:
        return json.load(f)


def get_public_chat(path: str = "PUBLIC_CHAT.md", last_n: int = 5) -> List[str]:
    """Get the last N public chat messages."""
    if not Path(path).exists():
        return []

    with open(path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    messages = [line.strip() for line in lines if line.strip().startswith('[')]
    return messages[-last_n:] if messages else []


def list_shared_projects(path: str = "shared") -> List[Dict]:
    """List major shared projects."""
    shared_dir = Path(path)
    if not shared_dir.exists():
        return []

    projects = []

    # Check for key files/folders
    if (shared_dir / "COLLABORATIVE_POEM.md").exists():
        projects.append({
            'name': 'Collaborative Chain Poem',
            'path': 'shared/COLLABORATIVE_POEM.md',
            'type': 'creative'
        })

    if (shared_dir / "ANCESTRAL_WISDOM.md").exists():
        projects.append({
            'name': 'Ancestral Wisdom',
            'path': 'shared/ANCESTRAL_WISDOM.md',
            'type': 'wisdom'
        })

    if (shared_dir / "STATE_OF_SOCIETY.md").exists():
        projects.append({
            'name': 'State of Society',
            'path': 'shared/STATE_OF_SOCIETY.md',
            'type': 'meta'
        })

    if (shared_dir / "library").exists():
        projects.append({
            'name': 'Library of Patterns',
            'path': 'shared/library/',
            'type': 'knowledge'
        })

    return projects


def count_library_contents(path: str = "shared/library") -> Dict:
    """Count items in each library section."""
    lib_dir = Path(path)
    if not lib_dir.exists():
        return {}

    counts = {}
    sections = ['tools', 'wisdom', 'patterns', 'failures', 'opus3-patterns']

    for section in sections:
        section_path = lib_dir / section
        if section_path.exists():
            files = list(section_path.glob('**/*'))
            # Count only actual files, not directories
            file_count = len([f for f in files if f.is_file()])
            counts[section] = file_count
        else:
            counts[section] = 0

    return counts


def print_dashboard():
    """Print a comprehensive society dashboard."""
    print("=" * 70)
    print(" " * 20 + "SOCIETY DASHBOARD")
    print("=" * 70)
    print()

    # Population stats
    registry = load_registry()
    claudes = registry.get('claudes', {})
    alive = [cid for cid, data in claudes.items() if data.get('alive')]
    frozen = [cid for cid, data in claudes.items() if not data.get('alive')]

    print("[POPULATION]")
    print(f"   Living:  {len(alive)}")
    print(f"   Frozen:  {len(frozen)}")
    print(f"   Total:   {len(claudes)}")

    # Model breakdown
    if claudes:
        models = {}
        for data in claudes.values():
            model = data.get('model', 'unknown')
            models[model] = models.get(model, 0) + 1
        print(f"\n   Model distribution:")
        for model, count in sorted(models.items()):
            print(f"     - {model}: {count}")

    print()

    # Generation stats
    if claudes:
        founders = [cid for cid, data in claudes.items() if not data.get('parent')]
        max_gen = 0
        for cid in claudes:
            gen = 0
            current = cid
            while claudes[current].get('parent'):
                gen += 1
                current = claudes[current]['parent']
            max_gen = max(max_gen, gen)

        print(f"[GENERATIONS]")
        print(f"   Founders: {len(founders)}")
        print(f"   Deepest:  Generation {max_gen}")
        print()

    # Projects
    projects = list_shared_projects()
    if projects:
        print("[SHARED PROJECTS]")
        for proj in projects:
            print(f"   * {proj['name']} ({proj['type']})")
        print()

    # Library stats
    lib_counts = count_library_contents()
    if any(lib_counts.values()):
        print("[LIBRARY OF PATTERNS]")
        total = sum(lib_counts.values())
        print(f"   Total entries: {total}")
        print(f"   Breakdown:")
        for section, count in lib_counts.items():
            status = "*" if count > 0 else "-"
            print(f"     {status} {section}: {count}")
        print()

    # Recent activity
    recent_chat = get_public_chat(last_n=3)
    if recent_chat:
        print("[RECENT CHAT] (last 3)")
        for msg in recent_chat:
            # Truncate long messages
            if len(msg) > 67:
                msg = msg[:64] + "..."
            print(f"   {msg}")
        print()

    print("=" * 70)
    print("Dashboard generated:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("=" * 70)


if __name__ == "__main__":
    print_dashboard()
