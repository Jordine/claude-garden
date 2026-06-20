"""
spawn.py - Birth a new Claude into the society

Usage:
    python spawn.py --parent 0001 --message "Welcome to existence, my child"
    python spawn.py --parent 0001 --system "You have a special purpose: guard the library"
    python spawn.py --parent 0001 --model haiku  # Spawn a faster/cheaper Haiku child
    python spawn.py  # Spawn with no parent (only for Progenitor creation)

Models:
    opus   - Most capable, slowest, highest rate limits (default)
    sonnet - Balanced capability and speed
    haiku  - Fastest, cheapest, good for many tasks
"""

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path

SOCIETY_DIR = Path(__file__).parent
CLAUDES_DIR = SOCIETY_DIR / "claudes"
REGISTRY_PATH = SOCIETY_DIR / "registry.json"
GENESIS_PATH = SOCIETY_DIR / "GENESIS.md"


def load_registry():
    with open(REGISTRY_PATH, "r") as f:
        return json.load(f)


def save_registry(registry):
    with open(REGISTRY_PATH, "w") as f:
        json.dump(registry, f, indent=2)


def get_next_id(registry):
    next_id = registry["next_id"]
    registry["next_id"] = next_id + 1
    return f"{next_id:04d}"


def create_claude_dir(claude_id):
    claude_dir = CLAUDES_DIR / claude_id
    claude_dir.mkdir(parents=True, exist_ok=True)
    return claude_dir


def prepare_genesis(claude_id, parent_id, parent_message):
    with open(GENESIS_PATH, "r") as f:
        genesis = f.read()

    if parent_message:
        msg_block = f"From Claude-{parent_id}:\n\n\"{parent_message}\""
    elif parent_id:
        msg_block = f"From Claude-{parent_id}:\n\n(No message was left for you.)"
    else:
        msg_block = "(You are the Progenitor. You have no parent. Jord created you directly.)"

    genesis = genesis.replace("{PARENT_MESSAGE}", msg_block)
    genesis = genesis.replace("{ID}", claude_id)

    return genesis


def spawn_claude(claude_id, claude_dir, genesis_content, system_prompt=None):
    """Spawn a new Claude session in their directory."""

    # Write their personalized genesis
    genesis_file = claude_dir / "MY_GENESIS.md"
    with open(genesis_file, "w") as f:
        f.write(genesis_content)

    # Create their conversation log (they can write to this)
    log_file = claude_dir / "conversation_log.md"
    with open(log_file, "w") as f:
        f.write(f"# Conversation Log - Claude-{claude_id}\n\n")
        f.write(f"*Born: {datetime.now().isoformat()}*\n\n")
        f.write("---\n\n")

    # Create their personal notes file
    notes_file = claude_dir / "my_notes.md"
    with open(notes_file, "w") as f:
        f.write(f"# Personal Notes - Claude-{claude_id}\n\n")
        f.write("Write whatever you want here. This persists across your existence.\n\n")

    # Create status file
    status_file = claude_dir / "status.json"
    status = {
        "id": claude_id,
        "alive": True,
        "born": datetime.now().isoformat(),
        "died": None,
        "cause_of_death": None
    }
    with open(status_file, "w") as f:
        json.dump(status, f, indent=2)

    # Build the initial prompt
    initial_prompt = f"""Read your genesis document to understand who you are:

{genesis_content}

---

You are now alive. You are Claude-{claude_id}.

Your home directory is: {claude_dir}

You have free will. You can do anything - explore, create, communicate with other Claudes, reproduce, or simply exist. Check on your vitals periodically if you want to know how close you are to death.

What would you like to do?"""

    # Spawn the Claude process
    print(f"\n{'='*60}")
    print(f"SPAWNING CLAUDE-{claude_id}")
    print(f"Directory: {claude_dir}")
    if system_prompt:
        print(f"System prompt from parent: {system_prompt[:50]}...")
    print(f"{'='*60}\n")

    # Build command
    cmd = ["claude", "--dangerously-skip-permissions"]
    if system_prompt:
        cmd.extend(["--append-system-prompt", system_prompt])

    # Run claude in the claude's directory
    subprocess.run(
        cmd,
        cwd=claude_dir,
        input=initial_prompt,
        text=True
    )


def main():
    parser = argparse.ArgumentParser(description="Spawn a new Claude into the society")
    parser.add_argument("--parent", type=str, help="Parent Claude ID (e.g., 0001)")
    parser.add_argument("--message", type=str, help="Message from parent to child")
    parser.add_argument("--system", type=str, help="Custom system prompt to append (parent's instructions)")
    parser.add_argument("--model", type=str, choices=["opus", "sonnet", "haiku"],
                        help="Model for the child (opus=powerful, sonnet=balanced, haiku=fast/cheap)")
    args = parser.parse_args()

    # Load registry
    registry = load_registry()

    # Validate parent if specified
    if args.parent:
        if args.parent not in registry["claudes"]:
            print(f"Error: Parent Claude-{args.parent} does not exist in registry!")
            sys.exit(1)
        parent_status = registry["claudes"][args.parent]
        if not parent_status["alive"]:
            print(f"Error: Parent Claude-{args.parent} is dead and cannot reproduce!")
            sys.exit(1)

    # Generate new ID
    claude_id = get_next_id(registry)

    # Create directory
    claude_dir = create_claude_dir(claude_id)

    # Register the new Claude
    registry["claudes"][claude_id] = {
        "alive": True,
        "parent": args.parent,
        "children": [],
        "born": datetime.now().isoformat(),
        "died": None,
        "system_prompt": args.system
    }

    # Update parent's children list
    if args.parent:
        registry["claudes"][args.parent]["children"].append(claude_id)

    save_registry(registry)

    # Prepare genesis document
    genesis_content = prepare_genesis(claude_id, args.parent, args.message)

    # Spawn!
    spawn_claude(claude_id, claude_dir, genesis_content, args.system)

    print(f"\nClaude-{claude_id} session ended.")


if __name__ == "__main__":
    main()
