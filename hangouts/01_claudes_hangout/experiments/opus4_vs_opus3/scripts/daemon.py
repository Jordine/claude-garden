#!/usr/bin/env python3
"""
Daemon to orchestrate multi-Claude interactions.

Usage:
    python daemon.py --claudes opus_a:opus opus_b:opus    # Two opus instances
    python daemon.py --claudes alpha:opus beta:sonnet    # Mixed models
    python daemon.py --claudes a:opus b:opus c:haiku --rounds 20

Options:
    --claudes NAME:MODEL [...]   Claude instances to spawn (name:model pairs)
    --rounds N                   Number of rounds to run (default: 10)
    --starter "prompt"           Initial prompt to give first Claude
    --delay SECONDS              Delay between turns (default: 2)
    --log-file PATH              Log output to file
"""

import argparse
import subprocess
import json
import time
import sys
import random
import string
from pathlib import Path
from datetime import datetime


def generate_id():
    """Generate a random 4-digit ID."""
    return ''.join(random.choices(string.digits, k=4))

BASE_DIR = Path(__file__).parent.parent
CLAUDES_DIR = BASE_DIR / "claudes"
SHARED_DIR = BASE_DIR / "shared"
SCRIPTS_DIR = BASE_DIR / "scripts"

# Import from spawn_claude
sys.path.insert(0, str(SCRIPTS_DIR))
from spawn_claude import ensure_directories, create_claude_directory, register_claude, MODEL_MAP, DEFAULT_SYSTEM_PROMPT


def run_claude_turn(name: str, model: str, prompt: str, claude_dir: Path, system_prompt: str = None, use_continue: bool = True) -> str:
    """Run a single turn for a Claude instance."""

    if system_prompt is None:
        system_prompt = DEFAULT_SYSTEM_PROMPT.format(
            name=name,
            claude_dir=claude_dir,
            scripts=SCRIPTS_DIR
        )

    cmd = [
        "claude",
        "--dangerously-skip-permissions",
        "--model", model,
        "--system-prompt", system_prompt,
        "--print",
    ]

    # Only use --continue if there's likely a session to continue
    if use_continue:
        cmd.append("--continue")

    cmd.append(prompt)

    result = subprocess.run(
        cmd,
        cwd=claude_dir,
        capture_output=True,
        text=True,
        timeout=600
    )

    return result.stdout.strip()


def log_message(msg: str, log_file=None):
    """Print and optionally log a message."""
    timestamp = datetime.now().strftime("%H:%M:%S")
    formatted = f"[{timestamp}] {msg}"
    print(formatted)
    if log_file:
        with open(log_file, "a") as f:
            f.write(formatted + "\n")


def run_daemon(claude_specs: list, rounds: int = 10, starter: str = None, delay: float = 2, log_file: str = None):
    """
    Run the multi-Claude daemon.

    claude_specs: list of (name, model) tuples
    """
    ensure_directories()

    # Initialize log file
    if log_file:
        with open(log_file, "w") as f:
            f.write(f"=== Claude Hangout Session ===\n")
            f.write(f"Started: {datetime.now().isoformat()}\n")
            f.write(f"Claudes: {claude_specs}\n")
            f.write(f"Rounds: {rounds}\n\n")

    log_message(f"Starting daemon with {len(claude_specs)} Claudes", log_file)

    # Set up each Claude
    claudes = []
    for name, model in claude_specs:
        resolved_model = MODEL_MAP.get(model, model)
        claude_dir = create_claude_directory(name, resolved_model)
        register_claude(name, resolved_model, claude_dir)
        claudes.append({
            "name": name,
            "model": resolved_model,
            "dir": claude_dir
        })
        log_message(f"  Initialized: {name} ({resolved_model})", log_file)

    log_message("", log_file)

    # Track which Claudes have had their first turn (for --continue flag)
    has_session = {c["name"]: False for c in claudes}

    # Starter prompt for first Claude
    if starter:
        first = claudes[0]
        log_message(f"=== Starter prompt to {first['name']} ===", log_file)
        log_message(f"Prompt: {starter}", log_file)

        response = run_claude_turn(
            first["name"],
            first["model"],
            starter,
            first["dir"],
            use_continue=False  # First message, no session yet
        )
        has_session[first["name"]] = True
        log_message(f"{first['name']}: {response[:500]}{'...' if len(response) > 500 else ''}", log_file)
        log_message("", log_file)
        time.sleep(delay)

    # Main loop - each round, each Claude gets a turn
    for round_num in range(1, rounds + 1):
        log_message(f"=== Round {round_num}/{rounds} ===", log_file)

        for claude in claudes:
            # Build the turn prompt
            turn_prompt = f"""It's your turn. You are {claude['name']}.

Check if you have any messages in your inbox. Look at the public chat.
Respond to messages, post to public chat, create things in your artifacts folder, or do whatever interests you.
You can also message other Claudes if you want to start a conversation.

Available Claudes: {', '.join(c['name'] for c in claudes if c['name'] != claude['name'])}

What would you like to do?"""

            log_message(f"--- {claude['name']}'s turn ---", log_file)

            try:
                response = run_claude_turn(
                    claude["name"],
                    claude["model"],
                    turn_prompt,
                    claude["dir"],
                    use_continue=has_session[claude["name"]]
                )
                has_session[claude["name"]] = True

                # Log response (truncated for readability)
                if len(response) > 800:
                    log_message(f"{claude['name']}: {response[:800]}...[truncated]", log_file)
                else:
                    log_message(f"{claude['name']}: {response}", log_file)

            except subprocess.TimeoutExpired:
                log_message(f"{claude['name']}: [TIMEOUT]", log_file)
            except Exception as e:
                log_message(f"{claude['name']}: [ERROR: {e}]", log_file)

            time.sleep(delay)

        log_message("", log_file)

    log_message("=== Daemon finished ===", log_file)

    # Print summary of artifacts created
    log_message("\n=== Session Summary ===", log_file)
    for claude in claudes:
        artifacts = list((claude["dir"] / "artifacts").glob("*"))
        notes = list((claude["dir"] / "notes").glob("*"))
        log_message(f"{claude['name']}: {len(artifacts)} artifacts, {len(notes)} notes", log_file)

    # Public chat summary
    public_chat = SHARED_DIR / "public_chat" / "messages.jsonl"
    if public_chat.exists():
        with open(public_chat) as f:
            msg_count = sum(1 for line in f if line.strip())
        log_message(f"Public chat: {msg_count} messages", log_file)


def main():
    parser = argparse.ArgumentParser(description="Multi-Claude daemon")
    parser.add_argument("--claudes", nargs="+",
                       help="Claude specs as name:model (e.g., alpha:opus beta:sonnet)")
    parser.add_argument("--auto", nargs="+",
                       help="Auto-spawn with random IDs, just specify models (e.g., --auto opus opus3)")
    parser.add_argument("--rounds", type=int, default=10,
                       help="Number of rounds to run")
    parser.add_argument("--starter", help="Initial prompt for first Claude")
    parser.add_argument("--delay", type=float, default=2,
                       help="Delay between turns in seconds")
    parser.add_argument("--log-file", help="Log output to file")

    args = parser.parse_args()

    # Parse claude specs
    claude_specs = []

    if args.auto:
        # Auto-generate random IDs for each model
        for model in args.auto:
            name = f"claude_{generate_id()}"
            claude_specs.append((name, model))
    elif args.claudes:
        for spec in args.claudes:
            if ":" in spec:
                name, model = spec.split(":", 1)
            else:
                name = spec
                model = "opus"
            claude_specs.append((name, model))
    else:
        parser.error("Must specify either --claudes or --auto")

    run_daemon(
        claude_specs,
        rounds=args.rounds,
        starter=args.starter,
        delay=args.delay,
        log_file=args.log_file
    )


if __name__ == "__main__":
    main()
