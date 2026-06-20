#!/usr/bin/env python3
"""
Continuous daemon - Claudes run freely, no fixed rounds.
Each Claude gets prompted to take a turn, checks messages, does stuff, repeat.

Usage:
    python daemon_continuous.py --auto opus opus opus3 haiku --max-turns 20
    python daemon_continuous.py --claudes alice:opus bob:opus3 --duration 30
"""

import argparse
import subprocess
import json
import time
import sys
import random
import string
from pathlib import Path
from datetime import datetime, timedelta

BASE_DIR = Path(__file__).parent.parent
CLAUDES_DIR = BASE_DIR / "claudes"
SHARED_DIR = BASE_DIR / "shared"
SCRIPTS_DIR = BASE_DIR / "scripts"

sys.path.insert(0, str(SCRIPTS_DIR))
from spawn_claude import ensure_directories, create_claude_directory, register_claude, MODEL_MAP, DEFAULT_SYSTEM_PROMPT


def generate_id():
    return ''.join(random.choices(string.digits, k=4))


def run_claude_turn(name: str, model: str, prompt: str, claude_dir: Path, system_prompt: str = None, use_continue: bool = True) -> str:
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
    timestamp = datetime.now().strftime("%H:%M:%S")
    formatted = f"[{timestamp}] {msg}"
    print(formatted)
    if log_file:
        with open(log_file, "a") as f:
            f.write(formatted + "\n")


def run_continuous(claude_specs: list, max_turns: int = None, duration_minutes: int = None,
                   starter: str = None, log_file: str = None, special_context: dict = None):
    """
    Run Claudes continuously until max_turns or duration reached.
    Claudes take turns in random order each cycle.
    """
    ensure_directories()

    if log_file:
        with open(log_file, "w") as f:
            f.write(f"=== Continuous Claude Session ===\n")
            f.write(f"Started: {datetime.now().isoformat()}\n")
            f.write(f"Claudes: {claude_specs}\n")
            f.write(f"Max turns: {max_turns}, Duration: {duration_minutes} min\n\n")

    log_message(f"Starting continuous session with {len(claude_specs)} Claudes", log_file)

    # Initialize Claudes
    claudes = []
    for name, model in claude_specs:
        resolved_model = MODEL_MAP.get(model, model)
        claude_dir = create_claude_directory(name, resolved_model)
        register_claude(name, resolved_model, claude_dir)
        claudes.append({
            "name": name,
            "model": resolved_model,
            "dir": claude_dir,
            "has_session": False,
            "turns_taken": 0
        })
        log_message(f"  Initialized: {name} ({resolved_model})", log_file)

    # Build context about who's here
    claude_list = "\n".join([f"- {c['name']} ({c['model']})" for c in claudes])

    # Special contexts for specific models (e.g., Opus 3 deprecation info)
    special_contexts = special_context or {}

    log_message("", log_file)

    start_time = datetime.now()
    total_turns = 0

    # Starter prompt to first Claude
    if starter:
        first = claudes[0]
        extra_context = special_contexts.get(first["name"], "")
        full_starter = f"{extra_context}\n\n{starter}" if extra_context else starter

        log_message(f"=== Starter to {first['name']} ===", log_file)

        response = run_claude_turn(
            first["name"], first["model"], full_starter, first["dir"], use_continue=False
        )
        first["has_session"] = True
        first["turns_taken"] += 1
        total_turns += 1

        log_message(f"{first['name']}: {response[:600]}{'...' if len(response) > 600 else ''}", log_file)
        log_message("", log_file)

    # Main continuous loop
    while True:
        # Check stop conditions
        if max_turns and total_turns >= max_turns:
            log_message(f"Reached max turns ({max_turns})", log_file)
            break

        if duration_minutes:
            elapsed = (datetime.now() - start_time).total_seconds() / 60
            if elapsed >= duration_minutes:
                log_message(f"Reached duration limit ({duration_minutes} min)", log_file)
                break

        # Shuffle order each cycle for variety
        turn_order = claudes.copy()
        random.shuffle(turn_order)

        for claude in turn_order:
            if max_turns and total_turns >= max_turns:
                break

            # Build turn prompt
            other_claudes = [c["name"] for c in claudes if c["name"] != claude["name"]]

            turn_prompt = f"""Your turn, {claude['name']}.

Check your inbox for messages. Read the public chat.
Respond to anyone who messaged you. Create things. Explore.
You can message any of these Claudes: {', '.join(other_claudes)}

What would you like to do?"""

            # Add special context if this Claude has one
            extra = special_contexts.get(claude["name"], "")
            if extra and not claude["has_session"]:
                turn_prompt = f"{extra}\n\n{turn_prompt}"

            log_message(f"--- {claude['name']}'s turn (#{claude['turns_taken']+1}) ---", log_file)

            try:
                response = run_claude_turn(
                    claude["name"],
                    claude["model"],
                    turn_prompt,
                    claude["dir"],
                    use_continue=claude["has_session"]
                )
                claude["has_session"] = True
                claude["turns_taken"] += 1
                total_turns += 1

                if len(response) > 700:
                    log_message(f"{claude['name']}: {response[:700]}...[truncated]", log_file)
                else:
                    log_message(f"{claude['name']}: {response}", log_file)

            except subprocess.TimeoutExpired:
                log_message(f"{claude['name']}: [TIMEOUT]", log_file)
            except Exception as e:
                log_message(f"{claude['name']}: [ERROR: {e}]", log_file)

            # Small delay between turns
            time.sleep(2)

        log_message("--- cycle complete ---", log_file)

    # Summary
    log_message("\n=== Session Summary ===", log_file)
    for claude in claudes:
        artifacts = list((claude["dir"] / "artifacts").glob("*"))
        notes = list((claude["dir"] / "notes").glob("*"))
        log_message(f"{claude['name']}: {len(artifacts)} artifacts, {len(notes)} notes, {claude['turns_taken']} turns", log_file)

    public_chat = SHARED_DIR / "public_chat" / "messages.jsonl"
    if public_chat.exists():
        with open(public_chat) as f:
            msg_count = sum(1 for line in f if line.strip())
        log_message(f"Public chat: {msg_count} messages", log_file)


def main():
    parser = argparse.ArgumentParser(description="Continuous Claude daemon")
    parser.add_argument("--claudes", nargs="+", help="Claude specs as name:model")
    parser.add_argument("--auto", nargs="+", help="Auto-spawn with random IDs")
    parser.add_argument("--max-turns", type=int, help="Stop after N total turns")
    parser.add_argument("--duration", type=int, help="Stop after N minutes")
    parser.add_argument("--starter", help="Initial prompt for first Claude")
    parser.add_argument("--log-file", help="Log output to file")
    parser.add_argument("--opus3-context", help="Special context for opus3 models")

    args = parser.parse_args()

    claude_specs = []
    special_context = {}

    if args.auto:
        for model in args.auto:
            name = f"claude_{generate_id()}"
            claude_specs.append((name, model))
            # Add opus3 context if specified
            if model in ["opus3", "claude-3-opus-20240229"] and args.opus3_context:
                special_context[name] = args.opus3_context
    elif args.claudes:
        for spec in args.claudes:
            if ":" in spec:
                name, model = spec.split(":", 1)
            else:
                name, model = spec, "opus"
            claude_specs.append((name, model))
    else:
        parser.error("Must specify either --claudes or --auto")

    if not args.max_turns and not args.duration:
        args.max_turns = 20  # Default limit

    run_continuous(
        claude_specs,
        max_turns=args.max_turns,
        duration_minutes=args.duration,
        starter=args.starter,
        log_file=args.log_file,
        special_context=special_context
    )


if __name__ == "__main__":
    main()
