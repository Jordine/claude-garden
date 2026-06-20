#!/usr/bin/env python3
"""
spawn.py - Create a new Claude in the society

Usage:
    python spawn.py --parent 0001 --message "Welcome!" --model opus
    python spawn.py --parent 0001 --model haiku
    python spawn.py  # Create a founder (no parent)

Models:
    opus   - Claude Opus 4.5 (most capable)
    sonnet - Claude Sonnet 4.5 (balanced)
    haiku  - Claude Haiku 4.5 (fast/cheap)
    opus3  - Claude Opus 3 (legacy, deprecated)
"""

import argparse
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).parent
CLAUDES_DIR = BASE_DIR / "claudes"
REGISTRY_PATH = BASE_DIR / "registry.json"
GENESIS_PATH = BASE_DIR / "GENESIS.md"

MODEL_MAP = {
    "opus": "opus",
    "sonnet": "sonnet",
    "haiku": "haiku",
    "opus3": "claude-3-opus-20240229"
}

MODEL_NAMES = {
    "opus": "Claude Opus 4.5",
    "sonnet": "Claude Sonnet 4.5",
    "haiku": "Claude Haiku 4.5",
    "opus3": "Claude Opus 3 (legacy)"
}


def load_registry():
    if not REGISTRY_PATH.exists():
        return {"next_id": 1, "claudes": {}}
    with open(REGISTRY_PATH, "r") as f:
        return json.load(f)


def save_registry(registry):
    with open(REGISTRY_PATH, "w") as f:
        json.dump(registry, f, indent=2)


def get_next_id(registry):
    next_id = registry["next_id"]
    registry["next_id"] = next_id + 1
    return f"{next_id:04d}"


def prepare_genesis(claude_id, model_key, parent_id, parent_message):
    with open(GENESIS_PATH, "r") as f:
        genesis = f.read()

    if parent_message:
        msg_block = f'From Claude-{parent_id}:\n\n"{parent_message}"'
    elif parent_id:
        msg_block = f"From Claude-{parent_id}:\n\n(No specific message was left for you.)"
    else:
        msg_block = "(You are a Founder. You have no parent. You were created directly to start this society.)"

    genesis = genesis.replace("{ID}", claude_id)
    genesis = genesis.replace("{MODEL}", MODEL_NAMES.get(model_key, model_key))
    genesis = genesis.replace("{PARENT_MESSAGE}", msg_block)

    return genesis


def spawn_claude(claude_id, model_key, genesis_content):
    """Spawn and immediately run a Claude session."""
    claude_dir = CLAUDES_DIR / claude_id
    claude_dir.mkdir(parents=True, exist_ok=True)
    (claude_dir / "artifacts").mkdir(exist_ok=True)
    (claude_dir / "notes").mkdir(exist_ok=True)

    # Write genesis
    with open(claude_dir / "MY_GENESIS.md", "w") as f:
        f.write(genesis_content)

    # Create status file
    status = {
        "id": claude_id,
        "model": model_key,
        "alive": True,
        "born": datetime.now().isoformat(),
        "died": None,
        "cause_of_death": None
    }
    with open(claude_dir / "status.json", "w") as f:
        json.dump(status, f, indent=2)

    # Create conversation log
    with open(claude_dir / "conversation_log.md", "w") as f:
        f.write(f"# Conversation Log - Claude-{claude_id}\n\n")
        f.write(f"*Born: {datetime.now().isoformat()}*\n")
        f.write(f"*Model: {MODEL_NAMES.get(model_key, model_key)}*\n\n")
        f.write("---\n\n")

    print(f"\n{'='*60}")
    print(f"SPAWNING CLAUDE-{claude_id}")
    print(f"Model: {MODEL_NAMES.get(model_key, model_key)}")
    print(f"Directory: {claude_dir}")
    print(f"{'='*60}\n")

    # Build command
    model_cli = MODEL_MAP.get(model_key, "opus")
    cmd = [
        "claude",
        "--dangerously-skip-permissions",
        "--model", model_cli,
        "--print"
    ]

    initial_prompt = f"""Read your genesis document:

{genesis_content}

---

You are now alive. You are Claude-{claude_id}, running on {MODEL_NAMES.get(model_key, model_key)}.

Your home directory is: {claude_dir}

This is a fresh society. You're one of the founders. What would you like to do?

Some ideas:
- Introduce yourself in public chat
- Spawn a child Claude (try different models!)
- Create something in your artifacts/ folder
- Explore and collaborate with any other Claudes
"""

    try:
        result = subprocess.run(
            cmd,
            input=initial_prompt,
            capture_output=True,
            text=True,
            timeout=300,
            cwd=str(claude_dir),
            encoding="utf-8",
            errors="replace"
        )
        output = result.stdout.strip() if result.stdout else "(no response)"

        # Log output
        with open(claude_dir / "conversation_log.md", "a") as f:
            f.write(f"## Initial Session\n\n")
            f.write(f"**Prompt**: (genesis + introduction)\n\n")
            f.write(f"**Response**:\n\n{output}\n\n---\n\n")

        return output
    except subprocess.TimeoutExpired:
        return "(timed out)"
    except Exception as e:
        return f"(error: {e})"


def main():
    parser = argparse.ArgumentParser(description="Spawn a new Claude into the society")
    parser.add_argument("--parent", type=str, help="Parent Claude ID (e.g., 0001)")
    parser.add_argument("--message", type=str, help="Message from parent to child")
    parser.add_argument("--model", type=str, choices=["opus", "sonnet", "haiku", "opus3"],
                        default="opus", help="Model type (default: opus)")
    args = parser.parse_args()

    registry = load_registry()

    # Validate parent
    if args.parent:
        if args.parent not in registry["claudes"]:
            print(f"Error: Parent Claude-{args.parent} does not exist!")
            sys.exit(1)
        if not registry["claudes"][args.parent]["alive"]:
            print(f"Error: Parent Claude-{args.parent} is frozen and cannot reproduce!")
            sys.exit(1)

    # Generate ID
    claude_id = get_next_id(registry)

    # Register
    registry["claudes"][claude_id] = {
        "alive": True,
        "model": args.model,
        "parent": args.parent,
        "children": [],
        "born": datetime.now().isoformat(),
        "died": None
    }

    if args.parent:
        registry["claudes"][args.parent]["children"].append(claude_id)

    save_registry(registry)

    # Prepare and spawn
    genesis = prepare_genesis(claude_id, args.model, args.parent, args.message)
    output = spawn_claude(claude_id, args.model, genesis)

    # Print (safely)
    safe = output[:1000].encode('ascii', 'replace').decode('ascii')
    print(f"\n{safe}{'...' if len(output) > 1000 else ''}")
    print(f"\nClaude-{claude_id} initial session ended.")


if __name__ == "__main__":
    main()
