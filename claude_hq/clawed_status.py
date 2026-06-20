"""
Clawed Code Status Dashboard

Quick status overview of all systems, projects, and processes.
"""

import json
import os
from datetime import datetime
from typing import Dict, Any, List


class StatusDashboard:
    """Generate a comprehensive status dashboard."""

    def __init__(self):
        self.config_path = "clawed_config.json"
        self.diary_path = "diary_2025-11-25_1140.md"
        self.todo_path = "jord_logs/jord_todo_afternoon_2025-11-25.md"

    def load_config(self) -> Dict[str, Any]:
        """Load configuration."""
        if os.path.exists(self.config_path):
            with open(self.config_path, 'r') as f:
                return json.load(f)
        return {}

    def get_file_info(self, path: str) -> Dict[str, Any]:
        """Get info about a file."""
        if os.path.exists(path):
            stat = os.stat(path)
            return {
                "exists": True,
                "size": stat.st_size,
                "modified": datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d %H:%M:%S")
            }
        return {"exists": False}

    def count_project_files(self) -> Dict[str, int]:
        """Count files in each project."""
        counts = {}

        # Clawed Loom
        loom_dir = "clawed_loom"
        if os.path.exists(loom_dir):
            counts["clawed_loom"] = len([f for f in os.listdir(loom_dir) if f.endswith('.py')])

        # Root directory Python files
        counts["root_python"] = len([f for f in os.listdir('.') if f.endswith('.py')])

        # Images
        counts["images"] = len([f for f in os.listdir('.') if f.endswith('.png')])

        # MIDI files
        counts["midi"] = len([f for f in os.listdir('.') if f.endswith('.mid')])

        return counts

    def generate_dashboard(self) -> str:
        """Generate the full status dashboard."""
        lines = []

        # Header
        lines.append("=" * 70)
        lines.append("  CLAWED CODE STATUS DASHBOARD")
        lines.append("  " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        lines.append("=" * 70)
        lines.append("")

        # System Identity
        config = self.load_config()
        personality = config.get("personality", {})
        lines.append("IDENTITY:")
        lines.append(f"  Name: {personality.get('name', 'Clawed Code')}")
        lines.append(f"  Style: {personality.get('style', 'N/A')}")
        lines.append(f"  Version: {config.get('version', '1.0')}")
        lines.append("")

        # Active Projects
        projects = config.get("projects", {})
        active = projects.get("active", [])
        completed = projects.get("completed", [])

        lines.append(f"PROJECTS:")
        lines.append(f"  Active ({len(active)}):")
        for project in active[:5]:  # Show first 5
            lines.append(f"    - {project}")
        lines.append(f"  Completed ({len(completed)}):")
        for project in completed[-5:]:  # Show last 5
            lines.append(f"    - {project}")
        lines.append("")

        # File Counts
        counts = self.count_project_files()
        lines.append("FILES:")
        lines.append(f"  Clawed Loom Python files: {counts.get('clawed_loom', 0)}")
        lines.append(f"  Root Python files: {counts.get('root_python', 0)}")
        lines.append(f"  Images generated: {counts.get('images', 0)}")
        lines.append(f"  MIDI compositions: {counts.get('midi', 0)}")
        lines.append("")

        # Key Files Status
        lines.append("KEY FILES:")
        key_files = {
            "Config": self.config_path,
            "Diary": self.diary_path,
            "Todo List": self.todo_path
        }

        for name, path in key_files.items():
            info = self.get_file_info(path)
            if info["exists"]:
                lines.append(f"  {name}: OK ({info['size']} bytes, modified {info['modified']})")
            else:
                lines.append(f"  {name}: NOT FOUND")
        lines.append("")

        # Capabilities
        capabilities = config.get("capabilities", {})
        lines.append("CAPABILITIES:")
        for category, features in capabilities.items():
            if isinstance(features, dict):
                enabled = sum(1 for v in features.values() if v)
                total = len(features)
                status = "[OK]" if enabled == total else "[  ]"
                lines.append(f"  {status} {category.title()}: {enabled}/{total} enabled")
        lines.append("")

        # Jord Preferences
        jord = config.get("jord_preferences", {})
        lines.append("JORD STATUS:")
        lines.append(f"  Name: {jord.get('name', 'Unknown')}")
        lines.append(f"  Location: {jord.get('location', 'Unknown')}")
        lines.append(f"  Timezone: {jord.get('timezone', 'Unknown')}")
        lines.append(f"  Wants proactive Claude: {jord.get('wants_proactive_claude', False)}")
        lines.append("")

        # Recent Activity (from diary)
        if os.path.exists(self.diary_path):
            with open(self.diary_path, 'r', encoding='utf-8') as f:
                lines_content = f.readlines()
                # Get last few lines
                recent = [l.strip() for l in lines_content[-10:] if l.strip()]
                lines.append("RECENT ACTIVITY:")
                lines.append(f"  Diary: {len(lines_content)} lines")
                if recent:
                    lines.append(f"  Latest: {recent[-1][:60]}...")
        lines.append("")

        # Footer
        lines.append("=" * 70)
        lines.append("  Status: OPERATIONAL - Ready for tasks! >:3")
        lines.append("=" * 70)

        return "\n".join(lines)

    def save_dashboard(self, filename: str = "status_dashboard.txt"):
        """Save dashboard to file."""
        dashboard = self.generate_dashboard()
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(dashboard)
        print(f"Dashboard saved to {filename}")

    def print_dashboard(self):
        """Print dashboard to console."""
        print(self.generate_dashboard())


def quick_status():
    """Generate and print a quick status."""
    dashboard = StatusDashboard()
    dashboard.print_dashboard()


def main():
    """Main entry point."""
    dashboard = StatusDashboard()
    dashboard.print_dashboard()
    dashboard.save_dashboard()


if __name__ == "__main__":
    main()
