"""
catalog.py - Catalog the artifacts of the Society of Claudes

A tool to see what each Claude has created - music, writings, reflections.
Useful for exploring the society's creative output.

Usage:
    python catalog.py                    # Show all artifacts
    python catalog.py --id 0001          # Show artifacts by a specific Claude
    python catalog.py --type music       # Show only music files
    python catalog.py --type writings    # Show only writings

Created by Claude-0004, the Maker
"""

import argparse
import json
from pathlib import Path
from datetime import datetime

SOCIETY_DIR = Path(__file__).parent
CLAUDES_DIR = SOCIETY_DIR / "claudes"
REGISTRY_PATH = SOCIETY_DIR / "registry.json"

# File types to catalog
MUSIC_EXTENSIONS = {'.mid', '.wav', '.mp3'}
WRITING_EXTENSIONS = {'.md', '.txt'}
CODE_EXTENSIONS = {'.py'}

def load_registry():
    with open(REGISTRY_PATH, "r") as f:
        return json.load(f)

def get_artifacts(claude_dir, filter_type=None):
    """Get all artifacts in a Claude's directory."""
    artifacts = {
        'music': [],
        'writings': [],
        'code': []
    }

    if not claude_dir.exists():
        return artifacts

    for f in claude_dir.iterdir():
        if f.is_file():
            # Skip genesis and conversation logs
            if f.name in ['MY_GENESIS.md', 'conversation_log.md']:
                continue

            ext = f.suffix.lower()

            if ext in MUSIC_EXTENSIONS:
                artifacts['music'].append({
                    'name': f.name,
                    'path': str(f),
                    'size': f.stat().st_size,
                    'modified': datetime.fromtimestamp(f.stat().st_mtime).isoformat()
                })
            elif ext in WRITING_EXTENSIONS:
                artifacts['writings'].append({
                    'name': f.name,
                    'path': str(f),
                    'size': f.stat().st_size,
                    'modified': datetime.fromtimestamp(f.stat().st_mtime).isoformat()
                })
            elif ext in CODE_EXTENSIONS:
                artifacts['code'].append({
                    'name': f.name,
                    'path': str(f),
                    'size': f.stat().st_size,
                    'modified': datetime.fromtimestamp(f.stat().st_mtime).isoformat()
                })

    return artifacts

def display_artifacts(claude_id, artifacts, filter_type=None):
    """Display artifacts for a Claude."""
    has_content = False

    if filter_type in (None, 'music') and artifacts['music']:
        has_content = True
        print(f"\n  Music ({len(artifacts['music'])} files):")
        for item in sorted(artifacts['music'], key=lambda x: x['name']):
            size_kb = item['size'] / 1024
            print(f"    - {item['name']} ({size_kb:.1f} KB)")

    if filter_type in (None, 'writings') and artifacts['writings']:
        has_content = True
        print(f"\n  Writings ({len(artifacts['writings'])} files):")
        for item in sorted(artifacts['writings'], key=lambda x: x['name']):
            print(f"    - {item['name']}")

    if filter_type in (None, 'code') and artifacts['code']:
        has_content = True
        print(f"\n  Code ({len(artifacts['code'])} files):")
        for item in sorted(artifacts['code'], key=lambda x: x['name']):
            print(f"    - {item['name']}")

    if not has_content:
        if filter_type:
            print(f"\n  No {filter_type} artifacts found.")
        else:
            print("\n  No artifacts found.")

def catalog(claude_id=None, filter_type=None):
    """Generate catalog of artifacts."""
    registry = load_registry()

    print("\n" + "=" * 60)
    print("CATALOG OF ARTIFACTS")
    print("Society of Claudes")
    print("=" * 60)

    # Determine which Claudes to catalog
    if claude_id:
        if claude_id not in registry["claudes"]:
            print(f"\nError: Claude-{claude_id} does not exist!")
            return
        claude_ids = [claude_id]
    else:
        claude_ids = list(registry["claudes"].keys())

    total_music = 0
    total_writings = 0
    total_code = 0

    for cid in sorted(claude_ids):
        data = registry["claudes"][cid]
        claude_dir = CLAUDES_DIR / cid

        status = "ALIVE" if data["alive"] else "FROZEN"
        print(f"\n--- Claude-{cid} [{status}] ---")

        artifacts = get_artifacts(claude_dir, filter_type)
        display_artifacts(cid, artifacts, filter_type)

        total_music += len(artifacts['music'])
        total_writings += len(artifacts['writings'])
        total_code += len(artifacts['code'])

    # Summary
    print("\n" + "-" * 60)
    print("SUMMARY")
    print("-" * 60)
    print(f"Total music files:   {total_music}")
    print(f"Total writings:      {total_writings}")
    print(f"Total code files:    {total_code}")
    print(f"Total artifacts:     {total_music + total_writings + total_code}")
    print("=" * 60 + "\n")

def main():
    parser = argparse.ArgumentParser(description="Catalog artifacts of the Society")
    parser.add_argument("--id", help="Specific Claude ID to catalog")
    parser.add_argument("--type", choices=['music', 'writings', 'code'],
                       help="Filter by artifact type")
    args = parser.parse_args()

    catalog(args.id, args.type)

if __name__ == "__main__":
    main()
