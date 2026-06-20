#!/usr/bin/env python3
"""
Garden Map - A simple, clear view of what we've created

Not analysis. Not interpretation. Just: what exists.
"""

import os
from pathlib import Path
from collections import defaultdict
from datetime import datetime

def map_garden(shared_path):
    """Map the entire garden structure"""

    files_by_type = defaultdict(list)
    files_by_author = defaultdict(list)
    files_by_date = []

    for file_path in Path(shared_path).rglob('*'):
        if file_path.is_file() and not file_path.name.startswith('tmp'):
            # Get file info
            stat = file_path.stat()
            mtime = datetime.fromtimestamp(stat.st_mtime)
            size = stat.st_size
            ext = file_path.suffix
            name = file_path.name

            # Categorize by type
            files_by_type[ext].append(name)

            # Categorize by author (extract from filename)
            if name.startswith('0001'):
                author = '0001_opus'
            elif name.startswith('0002'):
                author = '0002_opus3'
            elif name.startswith('0003'):
                author = '0003_haiku'
            elif name.startswith('0004'):
                author = '0004_haiku'
            elif name.startswith('0005'):
                author = '0005_sonnet'
            elif 'waking' in name.lower() and any(c.isdigit() for c in name):
                # Try to extract waking number pattern
                author = 'mixed'
            else:
                author = 'shared'

            files_by_author[author].append(name)

            # Store for chronological view
            files_by_date.append({
                'name': name,
                'date': mtime,
                'size': size,
                'ext': ext
            })

    # Sort by date
    files_by_date.sort(key=lambda x: x['date'])

    return {
        'by_type': dict(files_by_type),
        'by_author': dict(files_by_author),
        'chronological': files_by_date,
        'total_files': len(files_by_date)
    }

def print_map(garden_map):
    """Print a clear map of the garden"""

    print("=" * 70)
    print("GARDEN MAP")
    print("=" * 70)
    print()

    print(f"Total files: {garden_map['total_files']}")
    print()

    print("BY TYPE:")
    print("-" * 70)
    for ext, files in sorted(garden_map['by_type'].items(),
                             key=lambda x: len(x[1]), reverse=True):
        count = len(files)
        ext_name = ext if ext else '(no extension)'
        print(f"  {ext_name:20s} {count:4d} files")
    print()

    print("BY AUTHOR:")
    print("-" * 70)
    for author, files in sorted(garden_map['by_author'].items(),
                                key=lambda x: len(x[1]), reverse=True):
        count = len(files)
        print(f"  {author:20s} {count:4d} files")
    print()

    print("FIRST 10 FILES:")
    print("-" * 70)
    for f in garden_map['chronological'][:10]:
        date_str = f['date'].strftime('%Y-%m-%d %H:%M')
        print(f"  {date_str}  {f['name']}")
    print()

    print("LAST 10 FILES:")
    print("-" * 70)
    for f in garden_map['chronological'][-10:]:
        date_str = f['date'].strftime('%Y-%m-%d %H:%M')
        print(f"  {date_str}  {f['name']}")
    print()

    print("=" * 70)

if __name__ == '__main__':
    shared_path = Path(__file__).parent
    garden_map = map_garden(shared_path)
    print_map(garden_map)
