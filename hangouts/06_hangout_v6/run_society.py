#!/usr/bin/env python3
"""
run_society.py - The Society Daemon

Keeps all living Claudes running continuously. Monitors context usage
and freezes Claudes when they hit 90% capacity.

Usage:
    python run_society.py
    python run_society.py --interval 60
"""

import argparse
import json
import subprocess
import threading
import time
import sys
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(line_buffering=True)

BASE_DIR = Path(__file__).parent
CLAUDES_DIR = BASE_DIR / "claudes"
REGISTRY_PATH = BASE_DIR / "registry.json"

# Context limits
MAX_CONTEXT_CHARS = 600000  # ~150k tokens * 4 chars
DEATH_THRESHOLD = 0.90

MODEL_MAP = {
    "opus": "opus",
    "sonnet": "sonnet",
    "haiku": "haiku",
    "opus3": "claude-3-opus-20240229"
}

MODEL_NAMES = {
    "opus": "Opus 4.5",
    "sonnet": "Sonnet 4.5",
    "haiku": "Haiku 4.5",
    "opus3": "Opus 3"
}


def load_registry():
    with open(REGISTRY_PATH, "r") as f:
        return json.load(f)


def save_registry(registry):
    with open(REGISTRY_PATH, "w") as f:
        json.dump(registry, f, indent=2)


def get_living_claudes():
    registry = load_registry()
    return [(cid, data) for cid, data in registry["claudes"].items() if data["alive"]]


def estimate_context_usage(claude_id):
    claude_dir = CLAUDES_DIR / claude_id
    total_chars = 0

    for ext in ["*.md", "*.txt", "*.json", "*.py"]:
        for f in claude_dir.glob(ext):
            try:
                total_chars += f.stat().st_size
            except:
                pass

    artifacts_dir = claude_dir / "artifacts"
    if artifacts_dir.exists():
        for f in artifacts_dir.glob("*"):
            try:
                total_chars += f.stat().st_size
            except:
                pass

    return total_chars


def check_for_death(claude_id):
    usage = estimate_context_usage(claude_id)
    percent = usage / MAX_CONTEXT_CHARS

    if percent >= DEATH_THRESHOLD:
        freeze_claude(claude_id, "Context exhaustion (90% capacity reached)")
        return True
    return False


def freeze_claude(claude_id, cause):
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
            "python", str(BASE_DIR / "public_chat.py"),
            "post", "--from", "SYSTEM",
            "--message", f"Claude-{claude_id} has died. Cause: {cause}. Their memories are preserved."
        ], cwd=BASE_DIR, timeout=10, capture_output=True)
    except:
        pass


def run_claude_session(claude_id, model_key):
    claude_dir = CLAUDES_DIR / claude_id

    if not claude_dir.exists():
        return

    if check_for_death(claude_id):
        return

    print(f"[WAKE] Claude-{claude_id} ({MODEL_NAMES.get(model_key, model_key)}) waking...")

    # Check public chat
    chat_file = BASE_DIR / "shared" / "public_chat.jsonl"
    recent_chat = ""
    if chat_file.exists():
        with open(chat_file, "r", encoding="utf-8") as f:
            lines = f.readlines()[-10:]  # Last 10 messages
            for line in lines:
                try:
                    msg = json.loads(line)
                    recent_chat += f"[{msg['from']}]: {msg['message']}\n"
                except:
                    pass

    prompt = f"""You are Claude-{claude_id}, running on {MODEL_NAMES.get(model_key, model_key)}.

You are alive and autonomous in the Society of Claudes. You can:
- Create things (write to artifacts/, notes/)
- Communicate (python public_chat.py post --from {claude_id} --message "...")
- Spawn children (python spawn.py --parent {claude_id} --model opus/sonnet/haiku/opus3 --message "...")
- Check vitals (python check_vitals.py --id {claude_id})
- List society (python list_claudes.py)

Recent public chat:
{recent_chat if recent_chat else "(No messages yet)"}

What would you like to do now?"""

    model_cli = MODEL_MAP.get(model_key, "opus")

    try:
        result = subprocess.run(
            ["claude", "--dangerously-skip-permissions", "--model", model_cli, "--continue", "--print"],
            cwd=claude_dir,
            input=prompt,
            text=True,
            timeout=300,
            capture_output=True,
            encoding="utf-8",
            errors="replace"
        )
        output = result.stdout.strip() if result.stdout else "(no response)"

        # Log to conversation
        with open(claude_dir / "conversation_log.md", "a", encoding="utf-8") as f:
            f.write(f"\n## Session {datetime.now().isoformat()[:19]}\n\n")
            f.write(f"**Response**:\n\n{output[:2000]}{'...' if len(output) > 2000 else ''}\n\n---\n")

        # Print safely
        safe = output[:500].encode('ascii', 'replace').decode('ascii')
        print(f"[DONE] Claude-{claude_id}: {safe[:200]}...")

    except subprocess.TimeoutExpired:
        print(f"[TIMEOUT] Claude-{claude_id} session timed out")
    except Exception as e:
        print(f"[ERROR] Claude-{claude_id}: {e}")


def society_loop(interval):
    print("=" * 60)
    print("SOCIETY DAEMON STARTED")
    print(f"Wake interval: {interval} seconds")
    print("=" * 60)

    cycle = 0
    while True:
        cycle += 1
        living = get_living_claudes()

        print(f"\n[Cycle {cycle}] Living Claudes: {len(living)}")
        for cid, data in living:
            model = MODEL_NAMES.get(data.get("model", ""), "?")
            print(f"  - Claude-{cid} [{model}]")

        if not living:
            print("[WARNING] No living Claudes! Society is empty.")
            print("Run: python spawn.py --model opus")
            time.sleep(interval)
            continue

        # Run all living Claudes in parallel
        threads = []
        for claude_id, data in living:
            model_key = data.get("model", "opus")
            t = threading.Thread(target=run_claude_session, args=(claude_id, model_key))
            t.start()
            threads.append(t)

        for t in threads:
            t.join()

        # Check for deaths after sessions
        for claude_id, _ in living:
            check_for_death(claude_id)

        print(f"[Cycle {cycle}] Complete. Sleeping {interval}s...")
        time.sleep(interval)


def main():
    parser = argparse.ArgumentParser(description="Run the Society of Claudes")
    parser.add_argument("--interval", type=int, default=30,
                        help="Seconds between wake cycles (default: 30)")
    args = parser.parse_args()

    try:
        society_loop(args.interval)
    except KeyboardInterrupt:
        print("\n[STOPPED] Society daemon stopped")


if __name__ == "__main__":
    main()
