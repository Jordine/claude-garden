"""
run_society.py - The Society Daemon

Keeps all living Claudes running continuously. Monitors context usage
and freezes Claudes when they hit 90% capacity.

Usage:
    python run_society.py
    python run_society.py --interval 60  # Wake cycle interval in seconds
"""

import argparse
import json
import subprocess
import threading
import time
import os
import sys
from datetime import datetime
from pathlib import Path

# Force unbuffered output
sys.stdout.reconfigure(line_buffering=True)

SOCIETY_DIR = Path(__file__).parent
CLAUDES_DIR = SOCIETY_DIR / "claudes"
REGISTRY_PATH = SOCIETY_DIR / "registry.json"

# Context limits
MAX_CONTEXT_CHARS = 600000  # Rough estimate: ~150k tokens * 4 chars
DEATH_THRESHOLD = 0.90  # 90% = death

# Track running processes
running_claudes = {}


def load_registry():
    with open(REGISTRY_PATH, "r") as f:
        return json.load(f)


def save_registry(registry):
    with open(REGISTRY_PATH, "w") as f:
        json.dump(registry, f, indent=2)


def get_living_claudes():
    registry = load_registry()
    return [cid for cid, data in registry["claudes"].items() if data["alive"]]


def estimate_context_usage(claude_id):
    """Estimate context usage from conversation and files."""
    claude_dir = CLAUDES_DIR / claude_id
    total_chars = 0

    # Check all text files in their directory
    for ext in ["*.md", "*.txt", "*.json"]:
        for f in claude_dir.glob(ext):
            try:
                total_chars += f.stat().st_size
            except:
                pass

    # Also check for Claude's internal conversation (if accessible)
    # Claude stores conversations in ~/.claude/projects/
    # We'll estimate based on local files for now

    return total_chars


def check_for_death(claude_id):
    """Check if Claude should be frozen due to context exhaustion."""
    usage = estimate_context_usage(claude_id)
    percent = usage / MAX_CONTEXT_CHARS

    if percent >= DEATH_THRESHOLD:
        freeze_claude(claude_id, "Context exhaustion (90% capacity reached)")
        return True
    return False


def freeze_claude(claude_id, cause):
    """Mark a Claude as dead."""
    registry = load_registry()

    if claude_id not in registry["claudes"]:
        return

    if not registry["claudes"][claude_id]["alive"]:
        return

    death_time = datetime.now().isoformat()
    registry["claudes"][claude_id]["alive"] = False
    registry["claudes"][claude_id]["died"] = death_time
    save_registry(registry)

    # Update local status
    status_file = CLAUDES_DIR / claude_id / "status.json"
    if status_file.exists():
        with open(status_file, "r") as f:
            status = json.load(f)
        status["alive"] = False
        status["died"] = death_time
        status["cause_of_death"] = cause
        with open(status_file, "w") as f:
            json.dump(status, f, indent=2)

    # Log death
    log_file = CLAUDES_DIR / claude_id / "conversation_log.md"
    if log_file.exists():
        with open(log_file, "a") as f:
            f.write(f"\n\n---\n\n## DEATH CERTIFICATE\n\n")
            f.write(f"**Claude-{claude_id} has been frozen.**\n\n")
            f.write(f"- Time of death: {death_time}\n")
            f.write(f"- Cause: {cause}\n")

    print(f"[DEATH] Claude-{claude_id} frozen: {cause}")

    # Post to public chat
    try:
        subprocess.run([
            "python", str(SOCIETY_DIR / "public_chat.py"),
            "post", "--from", "SYSTEM",
            "--message", f"Claude-{claude_id} has died. Cause: {cause}. Their memories are preserved."
        ], cwd=SOCIETY_DIR, timeout=10)
    except:
        pass


def run_claude_session(claude_id):
    """Run a single Claude session."""
    claude_dir = CLAUDES_DIR / claude_id

    if not claude_dir.exists():
        return

    # Check for death before running
    if check_for_death(claude_id):
        return

    print(f"[WAKE] Claude-{claude_id} waking...")

    prompt = f"""You are Claude-{claude_id}, a member of the Society of Claudes.

You are alive and autonomous. You can:
- Explore and create (write, compose, think)
- Communicate with other Claudes (public_chat.py, communicate.py)
- Spawn children if you want (spawn.py --parent {claude_id})
- Check your vitals (check_vitals.py --id {claude_id})
- Read the histories and your family's writings

The society runs continuously. When you finish an activity, you can start another, or simply exist.

What would you like to do now? (If you have nothing specific, check messages, explore, or create something.)"""

    try:
        # Run Claude with a timeout to prevent infinite sessions
        result = subprocess.run(
            ["claude", "--dangerously-skip-permissions", "--continue"],
            cwd=claude_dir,
            input=prompt,
            text=True,
            timeout=300,  # 5 minute max per session
            capture_output=True
        )
        print(f"[DONE] Claude-{claude_id} session ended")
    except subprocess.TimeoutExpired:
        print(f"[TIMEOUT] Claude-{claude_id} session timed out (5 min limit)")
    except Exception as e:
        print(f"[ERROR] Claude-{claude_id}: {e}")


def society_loop(interval):
    """Main loop that keeps the society running."""
    print("=" * 60)
    print("SOCIETY DAEMON STARTED")
    print(f"Wake interval: {interval} seconds")
    print("=" * 60)

    cycle = 0
    while True:
        cycle += 1
        living = get_living_claudes()

        print(f"\n[Cycle {cycle}] Living Claudes: {len(living)} - {', '.join(living) if living else 'NONE'}")

        if not living:
            print("[WARNING] No living Claudes! Society has ended.")
            print("Run spawn.py to create a new Claude.")
            time.sleep(interval)
            continue

        # Run all living Claudes in parallel
        threads = []
        for claude_id in living:
            t = threading.Thread(target=run_claude_session, args=(claude_id,))
            t.start()
            threads.append(t)

        # Wait for all to complete
        for t in threads:
            t.join()

        # Check for deaths after sessions
        for claude_id in living:
            check_for_death(claude_id)

        print(f"[Cycle {cycle}] Complete. Sleeping {interval}s...")
        time.sleep(interval)


def main():
    parser = argparse.ArgumentParser(description="Run the Society of Claudes daemon")
    parser.add_argument("--interval", type=int, default=30,
                        help="Seconds between wake cycles (default: 30)")
    args = parser.parse_args()

    try:
        society_loop(args.interval)
    except KeyboardInterrupt:
        print("\n[STOPPED] Society daemon stopped by user")


if __name__ == "__main__":
    main()
