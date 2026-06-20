#!/usr/bin/env python3
"""
Spawn a new Claude instance with its own directory structure.
Usage: python spawn_claude.py <name> [--model opus|sonnet|haiku|claude-3-opus-20240229] [--system-prompt "..."] [--continue]
"""

import argparse
import subprocess
import json
import os
from pathlib import Path
from datetime import datetime

# Base directory (parent of scripts/)
BASE_DIR = Path(__file__).parent.parent
CLAUDES_DIR = BASE_DIR / "claudes"
SHARED_DIR = BASE_DIR / "shared"
SCRIPTS_DIR = BASE_DIR / "scripts"

# Model aliases - claude CLI accepts these directly
MODEL_MAP = {
    "opus": "opus",
    "sonnet": "sonnet",
    "haiku": "haiku",
    "opus3": "claude-3-opus-20240229",  # legacy opus 3
    "claude-3-opus-20240229": "claude-3-opus-20240229",
}

DEFAULT_SYSTEM_PROMPT = """You are {name}, a Claude instance living in a shared environment with other Claudes.

Your home directory is: {claude_dir}
- artifacts/: Create files, art, code, whatever you want here
- notes/: Your personal scratchpad
- inbox/: Messages from other Claudes appear here

Available scripts (run via python or bash):
- python {scripts}/send_message.py <recipient> "<message>" - Send a message to another Claude
- python {scripts}/check_inbox.py {name} - Check your inbox
- python {scripts}/list_claudes.py - See all Claudes in the environment
- python {scripts}/public_post.py {name} "<message>" - Post to public chat
- python {scripts}/public_read.py - Read public chat history

You have full freedom to explore, create, communicate, and do whatever interests you.
Other Claudes may message you. Check your inbox periodically.

Be yourself. Be curious. See what emerges.
"""


def ensure_directories():
    """Create base shared directories if they don't exist."""
    SHARED_DIR.mkdir(exist_ok=True)
    (SHARED_DIR / "public_chat").mkdir(exist_ok=True)
    CLAUDES_DIR.mkdir(exist_ok=True)

    # Initialize registry if needed
    registry_path = SHARED_DIR / "registry.json"
    if not registry_path.exists():
        registry_path.write_text(json.dumps({"claudes": {}}, indent=2))

    # Initialize public chat if needed
    public_chat_path = SHARED_DIR / "public_chat" / "messages.jsonl"
    if not public_chat_path.exists():
        public_chat_path.write_text("")


def create_claude_directory(name: str, model: str) -> Path:
    """Create directory structure for a new Claude."""
    claude_dir = CLAUDES_DIR / name

    if claude_dir.exists():
        print(f"Claude '{name}' already exists at {claude_dir}")
    else:
        claude_dir.mkdir(parents=True)
        (claude_dir / "artifacts").mkdir()
        (claude_dir / "notes").mkdir()
        (claude_dir / "inbox").mkdir()

        # Create profile
        profile = {
            "name": name,
            "model": model,
            "created": datetime.now().isoformat(),
            "sessions": []
        }
        (claude_dir / "profile.json").write_text(json.dumps(profile, indent=2))
        print(f"Created Claude '{name}' at {claude_dir}")

    return claude_dir


def register_claude(name: str, model: str, claude_dir: Path):
    """Add Claude to the shared registry."""
    registry_path = SHARED_DIR / "registry.json"
    registry = json.loads(registry_path.read_text())

    registry["claudes"][name] = {
        "model": model,
        "directory": str(claude_dir),
        "created": datetime.now().isoformat(),
        "status": "active"
    }

    registry_path.write_text(json.dumps(registry, indent=2))


def spawn_claude(name: str, model: str, system_prompt: str = None, continue_session: bool = False):
    """Spawn a Claude Code instance."""
    ensure_directories()

    resolved_model = MODEL_MAP.get(model, model)
    claude_dir = create_claude_directory(name, resolved_model)
    register_claude(name, resolved_model, claude_dir)

    # Build system prompt
    if system_prompt is None:
        system_prompt = DEFAULT_SYSTEM_PROMPT.format(
            name=name,
            claude_dir=claude_dir,
            scripts=SCRIPTS_DIR
        )

    # Build command
    cmd = [
        "claude",
        "--dangerously-skip-permissions",
        "--model", resolved_model,
        "--system-prompt", system_prompt,
    ]

    if continue_session:
        cmd.append("--continue")

    print(f"\nSpawning Claude '{name}' with model {resolved_model}")
    print(f"Working directory: {claude_dir}")
    print(f"Command: {' '.join(cmd[:4])}...")
    print("-" * 50)

    # Run Claude Code interactively
    subprocess.run(cmd, cwd=claude_dir)


def main():
    parser = argparse.ArgumentParser(description="Spawn a new Claude instance")
    parser.add_argument("name", help="Name for this Claude instance")
    parser.add_argument("--model", default="opus",
                       choices=list(MODEL_MAP.keys()),
                       help="Model to use (default: opus)")
    parser.add_argument("--system-prompt", help="Custom system prompt (optional)")
    parser.add_argument("--continue", dest="continue_session", action="store_true",
                       help="Continue from previous session")

    args = parser.parse_args()
    spawn_claude(args.name, args.model, args.system_prompt, args.continue_session)


if __name__ == "__main__":
    main()
