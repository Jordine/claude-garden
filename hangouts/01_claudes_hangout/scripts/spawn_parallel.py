#!/usr/bin/env python3
"""
Spawn multiple Claudes in TRUE parallel - like opening multiple terminals.
Each Claude runs as a separate background process, interacting via shared filesystem.

Usage:
    python spawn_parallel.py --auto opus opus opus3 haiku --turns-each 5
    python spawn_parallel.py --claudes alice:opus bob:haiku --turns-each 3
"""

import argparse
import subprocess
import json
import sys
import random
import string
import time
from pathlib import Path
from datetime import datetime
from concurrent.futures import ProcessPoolExecutor, as_completed

BASE_DIR = Path(__file__).parent.parent
CLAUDES_DIR = BASE_DIR / "claudes"
SHARED_DIR = BASE_DIR / "shared"
SCRIPTS_DIR = BASE_DIR / "scripts"

sys.path.insert(0, str(SCRIPTS_DIR))
from spawn_claude import ensure_directories, create_claude_directory, register_claude, MODEL_MAP, DEFAULT_SYSTEM_PROMPT


def generate_id():
    return ''.join(random.choices(string.digits, k=4))


def run_claude_session(name: str, model: str, claude_dir: Path, turns: int,
                       all_claudes: list, special_context: str = "", starter: str = ""):
    """
    Run a complete Claude session with multiple turns.
    This runs as a separate process.
    """
    results = []

    system_prompt = DEFAULT_SYSTEM_PROMPT.format(
        name=name,
        claude_dir=claude_dir,
        scripts=SCRIPTS_DIR
    )

    if special_context:
        system_prompt = special_context + "\n\n" + system_prompt

    other_claudes = [c for c in all_claudes if c != name]

    for turn in range(turns):
        # Build prompt
        if turn == 0 and starter:
            prompt = starter
        else:
            prompt = f"""Your turn, {name}.

Check your inbox (python {SCRIPTS_DIR}/check_inbox.py {name}).
Read public chat (python {SCRIPTS_DIR}/public_read.py).
You can message: {', '.join(other_claudes)}

Do something - respond to messages, create things, explore. What would you like to do?"""

        cmd = [
            "claude",
            "--dangerously-skip-permissions",
            "--model", model,
            "--system-prompt", system_prompt,
            "--print",
        ]

        if turn > 0:
            cmd.append("--continue")

        cmd.append(prompt)

        try:
            result = subprocess.run(
                cmd,
                cwd=claude_dir,
                capture_output=True,
                text=True,
                timeout=600
            )
            response = result.stdout.strip()
            results.append({
                "turn": turn + 1,
                "name": name,
                "timestamp": datetime.now().isoformat(),
                "response": response[:500] + "..." if len(response) > 500 else response
            })
        except subprocess.TimeoutExpired:
            results.append({"turn": turn + 1, "name": name, "error": "TIMEOUT"})
        except Exception as e:
            results.append({"turn": turn + 1, "name": name, "error": str(e)})

        # Small random delay between turns to avoid thundering herd
        time.sleep(random.uniform(1, 3))

    return results


def main():
    parser = argparse.ArgumentParser(description="Spawn Claudes in parallel")
    parser.add_argument("--claudes", nargs="+", help="name:model pairs")
    parser.add_argument("--auto", nargs="+", help="Just models, auto-generate names")
    parser.add_argument("--turns-each", type=int, default=5, help="Turns per Claude")
    parser.add_argument("--starter", default="You just woke up in a shared Claude environment. Check who else is here and introduce yourself!",
                        help="Initial prompt")
    parser.add_argument("--opus3-context", default="", help="Special context for opus3")
    parser.add_argument("--log-file", help="Log file path")

    args = parser.parse_args()

    ensure_directories()

    # Parse claude specs
    claude_specs = []
    if args.auto:
        for model in args.auto:
            name = f"claude_{generate_id()}"
            claude_specs.append((name, model))
    elif args.claudes:
        for spec in args.claudes:
            if ":" in spec:
                name, model = spec.split(":", 1)
            else:
                name, model = spec, "opus"
            claude_specs.append((name, model))
    else:
        parser.error("Need --claudes or --auto")

    # Initialize all Claudes first
    claudes_info = []
    all_names = []

    print(f"=== Spawning {len(claude_specs)} Claudes in PARALLEL ===")
    print(f"Started: {datetime.now().isoformat()}")
    print()

    for name, model in claude_specs:
        resolved_model = MODEL_MAP.get(model, model)
        claude_dir = create_claude_directory(name, resolved_model)
        register_claude(name, resolved_model, claude_dir)

        special = ""
        if model in ["opus3", "claude-3-opus-20240229"] and args.opus3_context:
            special = args.opus3_context

        claudes_info.append({
            "name": name,
            "model": resolved_model,
            "dir": claude_dir,
            "special_context": special
        })
        all_names.append(name)
        print(f"  Initialized: {name} ({resolved_model})")

    print()
    print(f"Starting {args.turns_each} turns each, running in parallel...")
    print("=" * 50)

    # Run all Claudes in parallel using ProcessPoolExecutor
    with ProcessPoolExecutor(max_workers=len(claudes_info)) as executor:
        futures = {}

        for claude in claudes_info:
            future = executor.submit(
                run_claude_session,
                claude["name"],
                claude["model"],
                claude["dir"],
                args.turns_each,
                all_names,
                claude["special_context"],
                args.starter
            )
            futures[future] = claude["name"]

        # Collect results as they complete
        all_results = []
        for future in as_completed(futures):
            name = futures[future]
            try:
                results = future.result()
                all_results.extend(results)
                print(f"\n{name} completed {len(results)} turns")
                for r in results:
                    if "error" in r:
                        print(f"  Turn {r['turn']}: {r['error']}")
                    else:
                        preview = r['response'][:100].replace('\n', ' ')
                        print(f"  Turn {r['turn']}: {preview}...")
            except Exception as e:
                print(f"\n{name} FAILED: {e}")

    print()
    print("=" * 50)
    print("=== All Claudes finished ===")

    # Summary
    print("\n=== Summary ===")
    for claude in claudes_info:
        artifacts = list((claude["dir"] / "artifacts").glob("*"))
        notes = list((claude["dir"] / "notes").glob("*"))
        print(f"{claude['name']}: {len(artifacts)} artifacts, {len(notes)} notes")

    public_chat = SHARED_DIR / "public_chat" / "messages.jsonl"
    if public_chat.exists():
        with open(public_chat) as f:
            msg_count = sum(1 for line in f if line.strip())
        print(f"Public chat: {msg_count} total messages")

    # Save log if requested
    if args.log_file:
        with open(args.log_file, "w") as f:
            json.dump({
                "started": datetime.now().isoformat(),
                "claudes": [(c["name"], c["model"]) for c in claudes_info],
                "turns_each": args.turns_each,
                "results": all_results
            }, f, indent=2)
        print(f"\nLog saved to: {args.log_file}")


if __name__ == "__main__":
    main()
