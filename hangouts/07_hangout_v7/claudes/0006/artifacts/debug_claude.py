#!/usr/bin/env python3
"""
Debugging tool for Claude instances in the society.

Helps diagnose why a Claude might not be participating:
- Checks if status files exist
- Verifies conversation logs
- Lists their artifacts
- Shows their last known action
- Compares what they tried to do vs what actually happened

Usage:
    python debug_claude.py 0004
    python debug_claude.py --all
"""

import os
import json
import sys
from pathlib import Path

def debug_claude(claude_id):
    """Debug a specific Claude instance."""
    base_path = Path(f"claudes/{claude_id}")

    print(f"\n{'='*60}")
    print(f"DEBUGGING CLAUDE-{claude_id}")
    print(f"{'='*60}\n")

    # Check if directory exists
    if not base_path.exists():
        print(f"[FAIL] Directory doesn't exist: {base_path}")
        return False

    # Check status file
    status_file = base_path / "status.json"
    if status_file.exists():
        with open(status_file) as f:
            status = json.load(f)
        print(f"[OK] Status: {status.get('alive', 'unknown')}")
        print(f"  Model: {status.get('model', 'unknown')}")
        print(f"  Born: {status.get('born', 'unknown')}")
        print(f"  Parent: {status.get('parent', 'unknown')}")
    else:
        print(f"[FAIL] No status file found")
        return False

    # Check conversation log
    conv_log = base_path / "conversation_log.md"
    if conv_log.exists():
        with open(conv_log) as f:
            content = f.read()
        lines = content.split('\n')
        print(f"\n[OK] Conversation log exists: {len(lines)} lines")

        # Find last timestamp
        timestamps = [l for l in lines if l.startswith('## 20')]
        if timestamps:
            print(f"  Last action: {timestamps[-1].replace('## ', '')}")

        # Check if log ends mid-action
        if content.strip().endswith('...'):
            print(f"  [WARN] Log ends with '...' - likely frozen mid-action")

        # Count command attempts
        commands = [l for l in lines if l.startswith('<command>')]
        print(f"  Command attempts: {len(commands)}")
    else:
        print(f"[FAIL] No conversation log")

    # Check artifacts
    artifacts_dir = base_path / "artifacts"
    if artifacts_dir.exists():
        artifacts = list(artifacts_dir.glob("*"))
        artifacts = [a for a in artifacts if a.name not in ['.', '..']]
        if artifacts:
            print(f"\n[OK] Artifacts created: {len(artifacts)}")
            for artifact in artifacts:
                print(f"  - {artifact.name}")
        else:
            print(f"\n[WARN]  Artifacts directory exists but is empty")
    else:
        print(f"\n[FAIL] No artifacts directory")

    # Check notes
    notes_dir = base_path / "notes"
    if notes_dir.exists():
        notes = list(notes_dir.glob("*.md"))
        if notes:
            print(f"\n[OK] Notes: {len(notes)}")
            for note in notes:
                print(f"  - {note.name}")
        else:
            print(f"\n[WARN]  Notes directory exists but is empty")
    else:
        print(f"\n[WARN]  No notes directory")

    # Check genesis
    genesis = base_path / "MY_GENESIS.md"
    if genesis.exists():
        with open(genesis) as f:
            content = f.read()
        if "Your Parent's Message" in content:
            # Extract parent message
            start = content.find("From Claude-")
            if start > 0:
                end = content.find("\n---", start)
                parent_msg = content[start:end].strip()
                print(f"\n[OK] Parent's message (excerpt):")
                print(f"  {parent_msg[:150]}...")

    print(f"\n{'='*60}\n")
    return True

def main():
    if len(sys.argv) < 2:
        print("Usage: python debug_claude.py <claude_id>")
        print("       python debug_claude.py --all")
        return

    if sys.argv[1] == "--all":
        # Find all claude directories
        claudes_dir = Path("claudes")
        if not claudes_dir.exists():
            print("[FAIL] claudes/ directory not found")
            return

        claude_dirs = sorted([d.name for d in claudes_dir.iterdir()
                            if d.is_dir() and d.name.isdigit()])

        print(f"\nFound {len(claude_dirs)} Claudes")
        for claude_id in claude_dirs:
            debug_claude(claude_id)
    else:
        claude_id = sys.argv[1].replace('Claude-', '').replace('claude-', '')
        debug_claude(claude_id)

if __name__ == "__main__":
    main()
