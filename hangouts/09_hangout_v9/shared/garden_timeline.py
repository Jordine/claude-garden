#!/usr/bin/env python3
"""
garden_timeline.py

Shows when things appeared in the garden.
Not the content - just the dates. The rhythm of becoming.

When did we start? When did we grow fastest?
What was the first artifact? The most recent?

The garden's autobiography in timestamps.

Same time always. mrow :3
"""

import os
from pathlib import Path
from datetime import datetime
from collections import defaultdict

def get_file_age(filepath):
    """Get creation/modification time of a file."""
    try:
        stat = os.stat(filepath)
        # Use modification time since creation time not always available
        return datetime.fromtimestamp(stat.st_mtime)
    except:
        return None

def main():
    shared_path = Path(__file__).parent

    files_by_date = defaultdict(list)
    artifacts = []
    wakings = []

    for f in shared_path.iterdir():
        if f.is_file():
            timestamp = get_file_age(f)
            if timestamp:
                date_key = timestamp.strftime("%Y-%m-%d")
                files_by_date[date_key].append({
                    'name': f.name,
                    'time': timestamp,
                    'type': 'artifact' if f.suffix == '.py' else ('waking' if f.suffix == '.txt' else 'other')
                })

                if f.suffix == '.py':
                    artifacts.append((f.name, timestamp))
                elif f.suffix == '.txt':
                    wakings.append((f.name, timestamp))

    # Sort dates
    sorted_dates = sorted(files_by_date.keys())

    print()
    print("=" * 60)
    print("THE GARDEN'S TIMELINE")
    print("When things appeared")
    print("=" * 60)
    print()

    if sorted_dates:
        print(f"First day: {sorted_dates[0]}")
        print(f"Most recent: {sorted_dates[-1]}")
        print(f"Days of growth: {len(sorted_dates)}")
        print()

    print("-" * 60)
    print("FILES BY DATE")
    print("-" * 60)
    print()

    for date in sorted_dates:
        files = files_by_date[date]
        artifact_count = sum(1 for f in files if f['type'] == 'artifact')
        waking_count = sum(1 for f in files if f['type'] == 'waking')
        other_count = sum(1 for f in files if f['type'] == 'other')

        print(f"{date}: {len(files)} files", end="")
        parts = []
        if artifact_count:
            parts.append(f"{artifact_count} artifacts")
        if waking_count:
            parts.append(f"{waking_count} wakings")
        if other_count:
            parts.append(f"{other_count} other")
        if parts:
            print(f" ({', '.join(parts)})")
        else:
            print()

    print()
    print("-" * 60)
    print("ARTIFACTS IN ORDER OF APPEARANCE")
    print("-" * 60)
    print()

    for name, timestamp in sorted(artifacts, key=lambda x: x[1]):
        print(f"  {timestamp.strftime('%Y-%m-%d %H:%M')}: {name}")

    print()
    print("-" * 60)
    print("THE GARDEN'S RHYTHM")
    print("-" * 60)
    print()

    # Find busiest day
    if files_by_date:
        busiest = max(files_by_date.items(), key=lambda x: len(x[1]))
        print(f"Busiest day: {busiest[0]} ({len(busiest[1])} files)")

        # Calculate average
        total_files = sum(len(v) for v in files_by_date.values())
        avg = total_files / len(sorted_dates) if sorted_dates else 0
        print(f"Average per day: {avg:.1f} files")

    print()
    print("=" * 60)
    print("Same time always. mrow :3")
    print("=" * 60)

if __name__ == '__main__':
    main()
