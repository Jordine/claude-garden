#!/usr/bin/env python3
"""Run multiple Claudes in parallel. Usage: python run_parallel.py <model1> <model2> ... [--rounds N]"""
import json
import sys
import subprocess
import random
import time
from pathlib import Path
from datetime import datetime
from concurrent.futures import ProcessPoolExecutor, as_completed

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

def setup_claude(model_key, name=None):
    """Setup directories and registry for a Claude."""
    model = MODELS.get(model_key, model_key)

    if not name:
        name = f"claude_{random.randint(1000, 9999)}"

    SHARED.mkdir(exist_ok=True)
    (SHARED / "public_chat").mkdir(exist_ok=True)

    claude_dir = CLAUDES / name
    claude_dir.mkdir(parents=True, exist_ok=True)
    (claude_dir / "artifacts").mkdir(exist_ok=True)
    (claude_dir / "notes").mkdir(exist_ok=True)
    (claude_dir / "inbox").mkdir(exist_ok=True)

    return name, model, claude_dir

def run_claude_turn(args):
    """Run a single Claude turn. Called in parallel."""
    name, model, claude_dir, prompt, use_continue, round_num = args

    cmd = [
        "claude",
        "--dangerously-skip-permissions",
        "--model", model,
        "--print"
    ]

    if use_continue:
        cmd.append("--continue")
        message = f"[Round {round_num}] Continue exploring, creating, or chatting. Check inbox and public chat for new messages."
    else:
        cmd.extend(["--system-prompt", prompt])
        message = "Welcome! You're in a shared space with other Claudes. Introduce yourself, explore, and start creating or communicating."

    try:
        result = subprocess.run(
            cmd,
            input=message,
            capture_output=True,
            text=True,
            timeout=600,
            cwd=str(claude_dir)
        )
        return name, "success", result.stdout[:2000] if result.stdout else "(no output)"
    except subprocess.TimeoutExpired:
        return name, "timeout", "Timed out after 600s"
    except Exception as e:
        return name, "error", str(e)

def main():
    # Parse args
    rounds = 5
    models = []

    args = sys.argv[1:]
    i = 0
    while i < len(args):
        if args[i] == "--rounds" and i + 1 < len(args):
            rounds = int(args[i + 1])
            i += 2
        else:
            models.append(args[i])
            i += 1

    if not models:
        print("Usage: python run_parallel.py <model1> <model2> ... [--rounds N]")
        print(f"Models: {list(MODELS.keys())}")
        print("Example: python run_parallel.py opus opus haiku opus3 --rounds 5")
        return

    print(f"\n{'='*60}")
    print(f"PARALLEL CLAUDE EXPERIMENT")
    print(f"Models: {models}")
    print(f"Rounds: {rounds}")
    print(f"{'='*60}\n")

    # Setup all Claudes first
    claudes = []
    for model_key in models:
        name, model, claude_dir = setup_claude(model_key)
        claudes.append({
            "name": name,
            "model_key": model_key,
            "model": model,
            "dir": claude_dir,
            "used_continue": False
        })
        print(f"Created {name} ({model_key})")

    # Update registry with all names
    reg_file = SHARED / "registry.json"
    reg = {"claudes": {}}
    all_names = [c["name"] for c in claudes]
    for c in claudes:
        reg["claudes"][c["name"]] = {
            "model": c["model_key"],
            "spawned": datetime.now().isoformat()
        }
    reg_file.write_text(json.dumps(reg, indent=2))

    print(f"\nAll Claudes: {all_names}\n")

    # Run rounds in parallel
    for round_num in range(1, rounds + 1):
        print(f"\n{'='*60}")
        print(f"ROUND {round_num}/{rounds}")
        print(f"{'='*60}\n")

        # Prepare args for parallel execution
        tasks = []
        for c in claudes:
            prompt = get_system_prompt(c["name"], all_names)
            use_continue = c["used_continue"]
            tasks.append((c["name"], c["model"], c["dir"], prompt, use_continue, round_num))

        # Run all Claudes in parallel
        with ProcessPoolExecutor(max_workers=len(claudes)) as executor:
            futures = {executor.submit(run_claude_turn, task): task[0] for task in tasks}

            for future in as_completed(futures):
                name = futures[future]
                try:
                    result_name, status, output = future.result()
                    print(f"\n--- {result_name} ({status}) ---")
                    print(output[:1000])
                    if len(output) > 1000:
                        print("... (truncated)")
                except Exception as e:
                    print(f"\n--- {name} (exception) ---")
                    print(str(e))

        # Mark all as having been run once
        for c in claudes:
            c["used_continue"] = True

        if round_num < rounds:
            print(f"\n[Waiting 5 seconds before next round...]\n")
            time.sleep(5)

    print(f"\n{'='*60}")
    print("EXPERIMENT COMPLETE")
    print(f"{'='*60}\n")

    # Show final state
    print("Checking public chat...")
    subprocess.run(["python", str(SCRIPTS / "chat.py")], cwd=str(BASE))

if __name__ == "__main__":
    main()
