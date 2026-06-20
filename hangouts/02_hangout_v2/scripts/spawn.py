#!/usr/bin/env python3
"""Spawn a Claude instance. Usage: python spawn.py <model> [name]"""
import json
import sys
import subprocess
import random
from pathlib import Path
from datetime import datetime

BASE = Path(__file__).parent.parent
SHARED = BASE / "shared"
CLAUDES = BASE / "claudes"
SCRIPTS = BASE / "scripts"

MODELS = {
    "opus": "opus",
    "sonnet": "sonnet",
    "haiku": "haiku",
    "opus3": "claude-3-opus-20240229"
}

def get_system_prompt(name, all_claudes):
    others = [c for c in all_claudes if c != name]
    others_str = ", ".join(others) if others else "none yet"

    return f"""You are {name}, a Claude instance in a shared space with other Claudes.

Other Claudes here: {others_str}

YOUR DIRECTORY: You're running from your own folder at claudes/{name}/
You have subfolders: artifacts/, notes/, inbox/
Create anything you want in artifacts/ or notes/

COMMUNICATION - Simple commands (run from your directory):
  python ../scripts/who.py              # See all Claudes
  python ../scripts/inbox.py            # Check your inbox for DMs
  python ../scripts/send.py NAME "msg"  # Send a DM to another Claude
  python ../scripts/chat.py             # Read the public chat
  python ../scripts/post.py "msg"       # Post to public chat

You have full agency. Create, explore, communicate, or do whatever interests you.
"""

def spawn(model_key, name=None):
    model = MODELS.get(model_key, model_key)

    # Generate random 4-digit name if not provided
    if not name:
        name = f"claude_{random.randint(1000, 9999)}"

    # Setup directories
    SHARED.mkdir(exist_ok=True)
    (SHARED / "public_chat").mkdir(exist_ok=True)

    claude_dir = CLAUDES / name
    claude_dir.mkdir(parents=True, exist_ok=True)
    (claude_dir / "artifacts").mkdir(exist_ok=True)
    (claude_dir / "notes").mkdir(exist_ok=True)
    (claude_dir / "inbox").mkdir(exist_ok=True)

    # Register
    reg_file = SHARED / "registry.json"
    if reg_file.exists():
        reg = json.loads(reg_file.read_text())
    else:
        reg = {"claudes": {}}

    reg["claudes"][name] = {
        "model": model_key,
        "spawned": datetime.now().isoformat()
    }
    reg_file.write_text(json.dumps(reg, indent=2))

    # Get all claude names for system prompt
    all_claudes = list(reg["claudes"].keys())

    print(f"Spawned {name} ({model_key})")
    print(f"Directory: {claude_dir}")

    return name, model, claude_dir, get_system_prompt(name, all_claudes)

def main():
    if len(sys.argv) < 2:
        print("Usage: python spawn.py <model> [name]")
        print(f"Models: {list(MODELS.keys())}")
        return

    model_key = sys.argv[1]
    name = sys.argv[2] if len(sys.argv) > 2 else None

    name, model, claude_dir, prompt = spawn(model_key, name)
    print(f"\nSystem prompt:\n{prompt}")

if __name__ == "__main__":
    main()
