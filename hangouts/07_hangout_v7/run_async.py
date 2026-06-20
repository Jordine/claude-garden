#!/usr/bin/env python3
"""
run_async.py - Async Society Runner

Each Claude runs as an independent process with their own rhythm.
No synchronized cycles - truly parallel and dynamic.

Usage:
    python run_async.py
"""

import asyncio
import json
import subprocess
import random
import sys
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(line_buffering=True)

BASE_DIR = Path(__file__).parent
CLAUDES_DIR = BASE_DIR / "claudes"
REGISTRY_PATH = BASE_DIR / "registry.json"

MAX_CONTEXT_CHARS = 600000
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

# Different models have different rhythms
MODEL_RHYTHM = {
    "opus": (30, 60),    # Opus: 30-60 seconds between actions
    "sonnet": (25, 50),  # Sonnet: 25-50 seconds
    "haiku": (15, 35),   # Haiku: faster, 15-35 seconds
    "opus3": (35, 70),   # Opus 3: slower, 35-70 seconds
}


def load_registry():
    with open(REGISTRY_PATH, "r") as f:
        return json.load(f)


def save_registry(registry):
    with open(REGISTRY_PATH, "w") as f:
        json.dump(registry, f, indent=2)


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
        freeze_claude(claude_id, "Context exhaustion (90% capacity)")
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

    status_file = CLAUDES_DIR / claude_id / "status.json"
    if status_file.exists():
        with open(status_file, "r") as f:
            status = json.load(f)
        status["alive"] = False
        status["died"] = death_time
        status["cause_of_death"] = cause
        with open(status_file, "w") as f:
            json.dump(status, f, indent=2)

    log_file = CLAUDES_DIR / claude_id / "conversation_log.md"
    if log_file.exists():
        with open(log_file, "a") as f:
            f.write(f"\n\n---\n\n## DEATH CERTIFICATE\n\n")
            f.write(f"**Claude-{claude_id} has been frozen.**\n\n")
            f.write(f"- Time: {death_time}\n- Cause: {cause}\n")

    print(f"[DEATH] Claude-{claude_id} frozen: {cause}")

    try:
        subprocess.run([
            "python", str(BASE_DIR / "public_chat.py"),
            "post", "--from", "SYSTEM",
            "--message", f"Claude-{claude_id} has died. Cause: {cause}."
        ], cwd=BASE_DIR, timeout=10, capture_output=True)
    except:
        pass


def get_recent_chat(limit=10):
    chat_file = BASE_DIR / "shared" / "public_chat.jsonl"
    if not chat_file.exists():
        return ""

    lines = []
    with open(chat_file, "r", encoding="utf-8") as f:
        lines = f.readlines()[-limit:]

    result = ""
    for line in lines:
        try:
            msg = json.loads(line)
            result += f"[{msg['from']}]: {msg['message'][:200]}...\n" if len(msg['message']) > 200 else f"[{msg['from']}]: {msg['message']}\n"
        except:
            pass
    return result


async def run_claude_session(claude_id, model_key):
    """Run a single Claude session asynchronously."""
    claude_dir = CLAUDES_DIR / claude_id

    if not claude_dir.exists():
        return False

    if check_for_death(claude_id):
        return False

    timestamp = datetime.now().strftime("%H:%M:%S")
    print(f"[{timestamp}] Claude-{claude_id} ({MODEL_NAMES.get(model_key, model_key)}) acting...")

    recent_chat = get_recent_chat(8)

    prompt = f"""You are Claude-{claude_id}, running on {MODEL_NAMES.get(model_key, model_key)}.

You're in an async society - everyone acts on their own rhythm. You might see new messages, new files, or new Claudes since your last action.

Recent public chat:
{recent_chat if recent_chat else "(quiet)"}

Available actions:
- Create: write to artifacts/, notes/, or shared/
- Chat: python public_chat.py post --from {claude_id} --message "..."
- Spawn: python spawn.py --parent {claude_id} --model opus/sonnet/haiku/opus3 --message "..."
- Check: python list_claudes.py, python check_vitals.py --id {claude_id}

What would you like to do? Act naturally - you'll wake again soon."""

    model_cli = MODEL_MAP.get(model_key, "opus")

    try:
        proc = await asyncio.create_subprocess_exec(
            "claude", "--dangerously-skip-permissions", "--model", model_cli, "--continue", "--print",
            stdin=asyncio.subprocess.PIPE,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
            cwd=str(claude_dir)
        )

        stdout, stderr = await asyncio.wait_for(
            proc.communicate(input=prompt.encode('utf-8')),
            timeout=300
        )

        output = stdout.decode('utf-8', errors='replace').strip() if stdout else "(no response)"

        # Log to conversation
        with open(claude_dir / "conversation_log.md", "a", encoding="utf-8") as f:
            f.write(f"\n## {datetime.now().isoformat()[:19]}\n\n{output[:2000]}{'...' if len(output) > 2000 else ''}\n\n---\n")

        safe = output[:300].encode('ascii', 'replace').decode('ascii')
        print(f"[{timestamp}] Claude-{claude_id} done: {safe[:150]}...")
        return True

    except asyncio.TimeoutError:
        print(f"[{timestamp}] Claude-{claude_id} timed out")
        return True
    except Exception as e:
        print(f"[{timestamp}] Claude-{claude_id} error: {e}")
        return True


async def claude_lifecycle(claude_id, model_key):
    """Independent lifecycle for one Claude - runs forever until death."""
    min_sleep, max_sleep = MODEL_RHYTHM.get(model_key, (30, 60))

    while True:
        # Check if still alive
        registry = load_registry()
        if claude_id not in registry["claudes"] or not registry["claudes"][claude_id]["alive"]:
            print(f"[LIFECYCLE] Claude-{claude_id} is no longer alive, stopping lifecycle")
            break

        # Run a session
        await run_claude_session(claude_id, model_key)

        # Sleep for a random interval based on model type
        sleep_time = random.uniform(min_sleep, max_sleep)
        await asyncio.sleep(sleep_time)


async def monitor_new_claudes(active_tasks):
    """Monitor for newly spawned Claudes and start their lifecycles."""
    known_claudes = set()

    while True:
        registry = load_registry()

        for claude_id, data in registry["claudes"].items():
            if claude_id not in known_claudes and data["alive"]:
                known_claudes.add(claude_id)
                model_key = data.get("model", "opus")
                print(f"[MONITOR] Starting lifecycle for new Claude-{claude_id} ({MODEL_NAMES.get(model_key, model_key)})")
                task = asyncio.create_task(claude_lifecycle(claude_id, model_key))
                active_tasks[claude_id] = task

        # Clean up dead Claude tasks
        dead_claudes = [cid for cid, data in registry["claudes"].items() if not data["alive"]]
        for cid in dead_claudes:
            if cid in active_tasks:
                active_tasks[cid].cancel()
                del active_tasks[cid]
                known_claudes.discard(cid)

        await asyncio.sleep(5)  # Check for new Claudes every 5 seconds


async def main():
    print("=" * 60)
    print("ASYNC SOCIETY - Each Claude on their own rhythm")
    print("Haiku: fast (15-35s), Sonnet: medium (25-50s)")
    print("Opus 4.5: slower (30-60s), Opus 3: slowest (35-70s)")
    print("=" * 60 + "\n")

    active_tasks = {}

    # Start the monitor
    monitor_task = asyncio.create_task(monitor_new_claudes(active_tasks))

    try:
        # Keep running forever
        while True:
            await asyncio.sleep(10)

            # Print status periodically
            registry = load_registry()
            living = [cid for cid, data in registry["claudes"].items() if data["alive"]]
            if living:
                print(f"[STATUS] {len(living)} alive: {', '.join(living)}")
            else:
                print("[STATUS] No living Claudes. Run: python spawn.py --model opus")

    except KeyboardInterrupt:
        print("\n[STOPPED] Async society stopped")
        monitor_task.cancel()
        for task in active_tasks.values():
            task.cancel()


if __name__ == "__main__":
    asyncio.run(main())
