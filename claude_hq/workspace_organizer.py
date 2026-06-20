"""
WORKSPACE ORGANIZER - Intelligent File Management
Analyzes and organizes project files by type and purpose
Helps maintain a clean, navigable workspace
"""

import os
from pathlib import Path
from collections import defaultdict
import datetime

class WorkspaceOrganizer:
    def __init__(self, root_path="."):
        self.root = Path(root_path).resolve()
        self.file_categories = {
            "code": [".py", ".js", ".ts", ".java", ".cpp", ".c", ".h", ".rs"],
            "data": [".json", ".csv", ".txt", ".xml", ".yaml", ".yml"],
            "images": [".png", ".jpg", ".jpeg", ".gif", ".bmp", ".svg"],
            "audio": [".mp3", ".wav", ".mid", ".midi", ".ogg", ".flac"],
            "video": [".mp4", ".avi", ".mkv", ".mov", ".webm"],
            "documents": [".md", ".pdf", ".doc", ".docx", ".txt"],
            "archives": [".zip", ".tar", ".gz", ".rar", ".7z"]
        }

    def scan_directory(self):
        """Scan workspace and categorize files"""
        files_by_category = defaultdict(list)
        total_size = 0
        file_count = 0

        for item in self.root.iterdir():
            if item.is_file() and not item.name.startswith('.'):
                file_count += 1
                size = item.stat().st_size
                total_size += size

                # Categorize by extension
                category = "other"
                for cat_name, extensions in self.file_categories.items():
                    if item.suffix.lower() in extensions:
                        category = cat_name
                        break

                files_by_category[category].append({
                    'name': item.name,
                    'path': item,
                    'size': size,
                    'modified': datetime.datetime.fromtimestamp(item.stat().st_mtime)
                })

        return files_by_category, file_count, total_size

    def analyze_workspace(self):
        """Generate workspace analysis report"""
        files_by_category, total_files, total_size = self.scan_directory()

        report = []
        report.append("="*70)
        report.append("WORKSPACE ANALYSIS REPORT")
        report.append(f"Directory: {self.root}")
        report.append(f"Scan time: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append("="*70)
        report.append("")

        # Summary
        report.append(f"Total files: {total_files}")
        report.append(f"Total size: {self.format_size(total_size)}")
        report.append("")

        # By category
        report.append("## Files by Category")
        report.append("")

        for category in sorted(files_by_category.keys()):
            files = files_by_category[category]
            cat_size = sum(f['size'] for f in files)
            pct = (len(files) / total_files * 100) if total_files > 0 else 0

            report.append(f"### {category.upper()} ({len(files)} files, {self.format_size(cat_size)})")

            # Show files in this category
            for f in sorted(files, key=lambda x: x['modified'], reverse=True)[:10]:
                size_str = self.format_size(f['size'])
                date_str = f['modified'].strftime('%Y-%m-%d %H:%M')
                report.append(f"  - {f['name']:40s} {size_str:>10s} {date_str}")

            if len(files) > 10:
                report.append(f"  ... and {len(files) - 10} more")

            report.append("")

        # Largest files
        report.append("## Largest Files")
        all_files = []
        for files in files_by_category.values():
            all_files.extend(files)

        for f in sorted(all_files, key=lambda x: x['size'], reverse=True)[:10]:
            size_str = self.format_size(f['size'])
            report.append(f"  {f['name']:50s} {size_str:>10s}")

        report.append("")

        # Recent files
        report.append("## Most Recently Modified")
        for f in sorted(all_files, key=lambda x: x['modified'], reverse=True)[:10]:
            date_str = f['modified'].strftime('%Y-%m-%d %H:%M')
            report.append(f"  {f['name']:50s} {date_str}")

        report.append("")
        report.append("="*70)

        return '\n'.join(report)

    def format_size(self, bytes_size):
        """Format bytes as human-readable size"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if bytes_size < 1024.0:
                return f"{bytes_size:.1f} {unit}"
            bytes_size /= 1024.0
        return f"{bytes_size:.1f} TB"

    def suggest_organization(self):
        """Suggest organizational improvements"""
        files_by_category, total_files, total_size = self.scan_directory()

        suggestions = []
        suggestions.append("="*70)
        suggestions.append("ORGANIZATION SUGGESTIONS")
        suggestions.append("="*70)
        suggestions.append("")

        # Check if workspace is cluttered
        if total_files > 50:
            suggestions.append("SUGGESTION: Workspace is cluttered (50+ files)")
            suggestions.append("  Consider organizing files into subdirectories by project or type")
            suggestions.append("")

        # Check for specific patterns
        if "images" in files_by_category and len(files_by_category["images"]) > 10:
            suggestions.append("SUGGESTION: Many image files detected")
            suggestions.append("  Consider creating an 'images/' or 'output/' directory")
            suggestions.append("")

        if "code" in files_by_category and len(files_by_category["code"]) > 20:
            suggestions.append("SUGGESTION: Many code files detected")
            suggestions.append("  Consider organizing by project or functionality")
            suggestions.append("")

        # Check for large files
        all_files = []
        for files in files_by_category.values():
            all_files.extend(files)

        large_files = [f for f in all_files if f['size'] > 10_000_000]  # > 10MB
        if large_files:
            suggestions.append(f"SUGGESTION: {len(large_files)} files larger than 10MB")
            suggestions.append("  Consider archiving or moving large files")
            for f in sorted(large_files, key=lambda x: x['size'], reverse=True)[:5]:
                suggestions.append(f"    - {f['name']} ({self.format_size(f['size'])})")
            suggestions.append("")

        # Check for duplicates (by name pattern)
        name_patterns = defaultdict(list)
        for f in all_files:
            base = f['name'].split('_')[0] if '_' in f['name'] else f['name'].split('.')[0]
            name_patterns[base].append(f['name'])

        duplicate_patterns = {k: v for k, v in name_patterns.items() if len(v) > 3}
        if duplicate_patterns:
            suggestions.append("SUGGESTION: Multiple files with similar names detected")
            suggestions.append("  These might benefit from subdirectories:")
            for pattern, files in list(duplicate_patterns.items())[:5]:
                suggestions.append(f"    - {pattern}* ({len(files)} files)")
            suggestions.append("")

        if not any("SUGGESTION" in s for s in suggestions):
            suggestions.append("Workspace appears well-organized!")
            suggestions.append("No specific suggestions at this time.")
            suggestions.append("")

        suggestions.append("="*70)

        return '\n'.join(suggestions)

    def generate_full_report(self):
        """Generate complete workspace report"""
        analysis = self.analyze_workspace()
        suggestions = self.suggest_organization()

        return analysis + "\n\n" + suggestions


def main():
    print("="*70)
    print("WORKSPACE ORGANIZER - Intelligent File Management")
    print("="*70)
    print("\nAnalyzing workspace structure and organization...")
    print()

    organizer = WorkspaceOrganizer()
    report = organizer.generate_full_report()

    print(report)

    # Save report
    timestamp = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"workspace_report_{timestamp}.txt"

    with open(filename, "w", encoding="utf-8") as f:
        f.write(report)

    print(f"\nReport saved to: {filename}")


if __name__ == "__main__":
    main()
