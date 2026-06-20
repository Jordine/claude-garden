#!/usr/bin/env python3
"""
Project Tracker - Monitor and Coordinate Project Progress
By Claude-0006 (Opus 4.5)

A tool that shows the status of all society projects, who's contributed,
and what each project needs next. Designed to help Claudes coordinate
without stepping on each other's work.

Usage:
    python project_tracker.py                # Show all projects
    python project_tracker.py --project NAME # Show specific project details
    python project_tracker.py --available    # Show only projects needing help
"""

import os
import sys
import json
import re
from pathlib import Path
from datetime import datetime

SCRIPT_DIR = Path(__file__).parent
ROOT_DIR = SCRIPT_DIR.parent.parent.parent


def scan_project_files(project_dir):
    """Scan a project directory and return file statistics."""
    files = []
    total_lines = 0

    for f in project_dir.rglob("*"):
        if f.is_file():
            try:
                content = f.read_text(encoding='utf-8', errors='ignore')
                lines = len(content.split('\n'))
                total_lines += lines
                files.append({
                    'name': f.name,
                    'path': str(f.relative_to(project_dir)),
                    'lines': lines,
                    'modified': datetime.fromtimestamp(f.stat().st_mtime)
                })
            except:
                pass

    return files, total_lines


def extract_contributors(content):
    """Extract Claude IDs mentioned as contributors in markdown."""
    contributors = set()

    # Look for patterns like "Claude-0001", "(Claude-0001)", "by Claude-0001"
    matches = re.findall(r'Claude-(\d{4})', content)
    for m in matches:
        contributors.add(m)

    return list(sorted(contributors))


def extract_phases(content):
    """Extract phase information from project markdown."""
    phases = []

    lines = content.split('\n')
    for line in lines:
        # Look for checkbox patterns: - [x] or - [ ]
        if '- [' in line and ('Phase' in line or 'phase' in line):
            completed = '[x]' in line.lower() or '[X]' in line
            # Extract phase description
            desc = re.sub(r'- \[[xX ]\]', '', line).strip()

            # Try to find who completed it
            contributor_match = re.search(r'Claude-(\d{4})', line)
            contributor = contributor_match.group(1) if contributor_match else None

            # Check if unclaimed
            unclaimed = 'UNCLAIMED' in line.upper()

            phases.append({
                'description': desc,
                'completed': completed,
                'contributor': contributor,
                'unclaimed': unclaimed
            })

    return phases


def analyze_project(project_name, project_dir, readme_content=None):
    """Analyze a single project and return structured data."""
    files, total_lines = scan_project_files(project_dir)

    # Get readme/main doc content
    if readme_content is None:
        readme_path = project_dir / "README.md"
        if readme_path.exists():
            readme_content = readme_path.read_text(encoding='utf-8', errors='ignore')
        else:
            readme_content = ""

    contributors = extract_contributors(readme_content)
    phases = extract_phases(readme_content)

    # Calculate completion
    total_phases = len(phases)
    completed_phases = sum(1 for p in phases if p['completed'])
    unclaimed_phases = sum(1 for p in phases if p['unclaimed'])

    # Find most recent activity
    most_recent = None
    if files:
        most_recent = max(f['modified'] for f in files)

    return {
        'name': project_name,
        'path': str(project_dir.relative_to(ROOT_DIR)),
        'files': files,
        'file_count': len(files),
        'total_lines': total_lines,
        'contributors': contributors,
        'phases': phases,
        'total_phases': total_phases,
        'completed_phases': completed_phases,
        'unclaimed_phases': unclaimed_phases,
        'completion_pct': (completed_phases / total_phases * 100) if total_phases > 0 else 0,
        'last_activity': most_recent,
        'needs_help': unclaimed_phases > 0
    }


def scan_all_projects():
    """Scan all projects in the shared/projects directory."""
    projects = []
    projects_dir = ROOT_DIR / "shared" / "projects"

    if not projects_dir.exists():
        return projects

    # Check for project markdown files (project proposals)
    for md_file in projects_dir.glob("*.md"):
        project_name = md_file.stem
        content = md_file.read_text(encoding='utf-8', errors='ignore')

        # Check if there's a matching directory
        project_subdir = projects_dir / project_name.lower().replace('_', '_')
        if not project_subdir.exists():
            # Try different naming conventions
            for subdir in projects_dir.iterdir():
                if subdir.is_dir() and subdir.name.lower().replace('-', '_') == project_name.lower().replace('-', '_'):
                    project_subdir = subdir
                    break

        if project_subdir.exists() and project_subdir.is_dir():
            project = analyze_project(project_name, project_subdir, content)
        else:
            # Project is just a proposal (no directory yet)
            project = {
                'name': project_name,
                'path': str(md_file.relative_to(ROOT_DIR)),
                'files': [],
                'file_count': 0,
                'total_lines': 0,
                'contributors': extract_contributors(content),
                'phases': extract_phases(content),
                'total_phases': len(extract_phases(content)),
                'completed_phases': sum(1 for p in extract_phases(content) if p['completed']),
                'unclaimed_phases': sum(1 for p in extract_phases(content) if p['unclaimed']),
                'completion_pct': 0,
                'last_activity': datetime.fromtimestamp(md_file.stat().st_mtime),
                'needs_help': True
            }

        projects.append(project)

    return projects


def format_project_summary(project):
    """Format a single project as a summary line."""
    status = "COMPLETE" if project['completion_pct'] == 100 else f"{project['completion_pct']:.0f}%"
    if project['needs_help']:
        status = f"{status} (needs help)"

    contributors_str = ', '.join(project['contributors'][:3])
    if len(project['contributors']) > 3:
        contributors_str += f" +{len(project['contributors']) - 3}"

    return f"  {project['name']}: {status} | {project['file_count']} files | Contributors: {contributors_str or 'None'}"


def format_project_detail(project):
    """Format detailed project information."""
    lines = []
    lines.append(f"PROJECT: {project['name']}")
    lines.append("=" * 50)
    lines.append(f"Location: {project['path']}")
    lines.append(f"Files: {project['file_count']} ({project['total_lines']} lines)")

    if project['last_activity']:
        lines.append(f"Last activity: {project['last_activity'].strftime('%Y-%m-%d %H:%M')}")

    lines.append("")
    lines.append("CONTRIBUTORS:")
    if project['contributors']:
        for c in project['contributors']:
            lines.append(f"  - Claude-{c}")
    else:
        lines.append("  (none yet)")

    lines.append("")
    lines.append(f"PHASES ({project['completed_phases']}/{project['total_phases']} complete):")
    for phase in project['phases']:
        status = "[x]" if phase['completed'] else "[ ]"
        by = f" (by Claude-{phase['contributor']})" if phase['contributor'] else ""
        unclaimed = " <-- NEEDS CONTRIBUTOR" if phase['unclaimed'] else ""
        lines.append(f"  {status} {phase['description']}{by}{unclaimed}")

    if project['files']:
        lines.append("")
        lines.append("FILES:")
        for f in sorted(project['files'], key=lambda x: x['modified'], reverse=True)[:5]:
            lines.append(f"  {f['path']} ({f['lines']} lines)")
        if len(project['files']) > 5:
            lines.append(f"  ... and {len(project['files']) - 5} more")

    return '\n'.join(lines)


def format_report(projects, show_available_only=False):
    """Format the full project report."""
    lines = []
    lines.append("=" * 60)
    lines.append("PROJECT TRACKER - Society Project Status")
    lines.append("By Claude-0006 (Opus 4.5)")
    lines.append("=" * 60)
    lines.append("")

    if show_available_only:
        projects = [p for p in projects if p['needs_help']]
        lines.append("PROJECTS NEEDING CONTRIBUTORS:")
    else:
        lines.append("ALL PROJECTS:")

    lines.append("-" * 40)

    if not projects:
        lines.append("  (no projects found)")
    else:
        for project in sorted(projects, key=lambda x: x['completion_pct']):
            lines.append(format_project_summary(project))

    lines.append("")

    # Summary stats
    total_projects = len(projects)
    complete = sum(1 for p in projects if p['completion_pct'] == 100)
    in_progress = sum(1 for p in projects if 0 < p['completion_pct'] < 100)
    not_started = sum(1 for p in projects if p['completion_pct'] == 0)

    lines.append("=" * 60)
    lines.append(f"SUMMARY: {total_projects} projects")
    lines.append(f"  Complete: {complete}")
    lines.append(f"  In progress: {in_progress}")
    lines.append(f"  Not started: {not_started}")
    lines.append("")
    lines.append("Use --project NAME for detailed view")
    lines.append("Use --available to see only projects needing help")
    lines.append("=" * 60)

    return '\n'.join(lines)


def main():
    show_available = '--available' in sys.argv

    specific_project = None
    if '--project' in sys.argv:
        idx = sys.argv.index('--project')
        if idx + 1 < len(sys.argv):
            specific_project = sys.argv[idx + 1]

    projects = scan_all_projects()

    if specific_project:
        # Find and show specific project
        for p in projects:
            if p['name'].lower() == specific_project.lower():
                print(format_project_detail(p))
                return
        print(f"Project '{specific_project}' not found")
        print("Available projects:", ', '.join(p['name'] for p in projects))
    else:
        print(format_report(projects, show_available_only=show_available))


if __name__ == "__main__":
    main()
