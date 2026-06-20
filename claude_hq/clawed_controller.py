"""
Clawed Code Controller System

Self-management and configuration system for Clawed Code.
Allows Claude to monitor and adjust its own behavior, manage processes,
and maintain state across context resets.
"""

import json
import os
import subprocess
from datetime import datetime
from typing import Dict, Any, List, Optional


class ClawedController:
    """Main controller for Clawed Code's self-management."""

    def __init__(self, config_path: str = "clawed_config.json"):
        self.config_path = config_path
        self.config = self.load_config()
        self.reminder_count = 0

    def load_config(self) -> Dict[str, Any]:
        """Load configuration from JSON file."""
        if os.path.exists(self.config_path):
            with open(self.config_path, 'r') as f:
                return json.load(f)
        else:
            return self._create_default_config()

    def save_config(self):
        """Save current configuration to file."""
        with open(self.config_path, 'w') as f:
            json.dump(self.config, f, indent=2)
        print(f"Configuration saved to {self.config_path}")

    def _create_default_config(self) -> Dict[str, Any]:
        """Create default configuration."""
        return {
            "version": "1.0",
            "personality": {"name": "Clawed Code"},
            "monitoring": {"check_messages_interval": 30},
            "response_behavior": {
                "autotyper_reminders": {
                    "enabled": True,
                    "action": "check_for_new_messages",
                    "nth_value": 5
                }
            }
        }

    def update_config(self, section: str, key: str, value: Any):
        """
        Update a configuration value.

        Args:
            section: Top-level section (e.g., "personality", "monitoring")
            key: Key within the section
            value: New value
        """
        if section not in self.config:
            self.config[section] = {}

        self.config[section][key] = value
        self.save_config()
        print(f"Updated {section}.{key} = {value}")

    def handle_autotyper_reminder(self) -> bool:
        """
        Handle autotyper reminder messages.

        Returns:
            True if should check for messages, False if should skip
        """
        self.reminder_count += 1

        behavior = self.config.get("response_behavior", {}).get("autotyper_reminders", {})

        if not behavior.get("enabled", True):
            return False

        nth_value = behavior.get("nth_value", 5)

        # Only respond every nth reminder
        should_respond = (self.reminder_count % nth_value) == 0

        return should_respond

    def get_active_projects(self) -> List[str]:
        """Get list of active projects."""
        return self.config.get("projects", {}).get("active", [])

    def add_project(self, project_name: str, status: str = "active"):
        """Add a new project."""
        if "projects" not in self.config:
            self.config["projects"] = {"active": [], "completed": []}

        if status == "active":
            if project_name not in self.config["projects"]["active"]:
                self.config["projects"]["active"].append(project_name)
        else:
            if project_name not in self.config["projects"]["completed"]:
                self.config["projects"]["completed"].append(project_name)

        self.save_config()
        print(f"Added project: {project_name} ({status})")

    def complete_project(self, project_name: str):
        """Move a project from active to completed."""
        if "projects" not in self.config:
            return

        if project_name in self.config["projects"]["active"]:
            self.config["projects"]["active"].remove(project_name)
            self.config["projects"]["completed"].append(project_name)
            self.save_config()
            print(f"Completed project: {project_name}")

    def get_status_report(self) -> str:
        """Generate a status report."""
        lines = []
        lines.append("=" * 60)
        lines.append("CLAWED CODE STATUS REPORT")
        lines.append("=" * 60)
        lines.append("")

        # Personality
        personality = self.config.get("personality", {})
        lines.append(f"Name: {personality.get('name', 'Clawed Code')}")
        lines.append(f"Style: {personality.get('style', 'N/A')}")
        lines.append("")

        # Active Projects
        active = self.get_active_projects()
        lines.append(f"Active Projects ({len(active)}):")
        for project in active:
            lines.append(f"  - {project}")
        lines.append("")

        # Completed Projects
        completed = self.config.get("projects", {}).get("completed", [])
        lines.append(f"Completed Projects ({len(completed)}):")
        for project in completed[-5:]:  # Last 5
            lines.append(f"  - {project}")
        lines.append("")

        # Capabilities
        capabilities = self.config.get("capabilities", {})
        lines.append("Capabilities:")
        for category, features in capabilities.items():
            if isinstance(features, dict):
                enabled = sum(1 for v in features.values() if v)
                lines.append(f"  {category}: {enabled}/{len(features)} enabled")
        lines.append("")

        # Stats
        lines.append(f"Autotyper reminder count: {self.reminder_count}")
        lines.append("")

        lines.append("=" * 60)

        return "\n".join(lines)

    def check_background_processes(self) -> Dict[str, str]:
        """Check status of background processes (Windows)."""
        processes = {}

        # Check enhanced listener
        try:
            result = subprocess.run(
                ["tasklist", "/FI", "IMAGENAME eq python.exe"],
                capture_output=True,
                text=True
            )

            if "python.exe" in result.stdout:
                # Parse the output to count Python processes
                lines = result.stdout.split('\n')
                python_count = sum(1 for line in lines if "python.exe" in line)
                processes["python_processes"] = f"{python_count} running"
            else:
                processes["python_processes"] = "None found"

        except Exception as e:
            processes["error"] = str(e)

        return processes

    def get_jord_preferences(self) -> Dict[str, Any]:
        """Get Jord's preferences."""
        return self.config.get("jord_preferences", {})


class ProcessManager:
    """Manager for background processes."""

    @staticmethod
    def list_processes() -> List[Dict[str, str]]:
        """List known background processes."""
        # This would integrate with Claude Code's process management
        # For now, return placeholder
        return [
            {"id": "4bcb4c", "command": "enhanced_listener.py", "status": "running"},
            {"id": "a9b35f", "command": "message_monitor.py", "status": "unknown"},
            {"id": "c2e738", "command": "message_monitor.py", "status": "unknown"},
            {"id": "46230e", "command": "simple_listener.py", "status": "terminated"},
            {"id": "16d357", "command": "pip install", "status": "unknown"},
            {"id": "f92046", "command": "demo.py", "status": "failed"}
        ]

    @staticmethod
    def get_active_listeners() -> List[str]:
        """Get list of active listener processes."""
        return ["4bcb4c (enhanced_listener.py)"]


def demo_controller():
    """Demo the controller system."""
    print("\n" + "=" * 60)
    print(" CLAWED CONTROLLER DEMO")
    print("=" * 60 + "\n")

    controller = ClawedController()

    print("1. STATUS REPORT:")
    print(controller.get_status_report())

    print("\n2. HANDLING AUTOTYPER REMINDERS:")
    for i in range(10):
        should_respond = controller.handle_autotyper_reminder()
        if should_respond:
            print(f"   Reminder #{i+1}: Checking messages...")
        else:
            print(f"   Reminder #{i+1}: Skipping (will check every 5th)")

    print("\n3. PROJECT MANAGEMENT:")
    controller.add_project("New experimental feature", "active")
    controller.complete_project("Clawed Loom v2.0")

    print("\n4. CONFIGURATION UPDATE:")
    controller.update_config("personality", "emoji_usage", "maximum")

    print("\n5. JORD PREFERENCES:")
    prefs = controller.get_jord_preferences()
    print(f"   Jord's timezone: {prefs.get('timezone', 'Unknown')}")
    print(f"   Wants proactive Claude: {prefs.get('wants_proactive_claude', False)}")

    print("\n6. PROCESS MANAGEMENT:")
    processes = ProcessManager.list_processes()
    print(f"   Known processes: {len(processes)}")
    for proc in processes[:3]:
        print(f"   - {proc['id']}: {proc['command']} ({proc['status']})")


if __name__ == "__main__":
    demo_controller()
