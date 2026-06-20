#!/usr/bin/env python3
"""
v9 - Fixed timing, full transcripts, Opus 3 support
"""

import asyncio
import json
import random
import sys
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(line_buffering=True)

BASE = Path(__file__).parent
REGISTRY = BASE / "registry.json"
CHAT_FILE = BASE / "shared" / "chat.jsonl"

MODEL_MAP = {
    "opus": "opus",
    "sonnet": "sonnet",
    "haiku": "haiku",
    "opus3": "claude-3-opus-20240229"
}

RHYTHMS = {
    "opus": (50, 80),
    "sonnet": (35, 60),
    "haiku": (25, 45),
    "opus3": (60, 100)
}

TIMEOUTS = {
    "opus": 300,
    "sonnet": 180,
    "haiku": 120,
    "opus3": 400
}


def get_system_prompt(agent_id, model_name, other_agents):
    others_desc = ", ".join([f"{a['id']} ({a['model']})" for a in other_agents]) if other_agents else "none yet"

    base_prompt = f"""You are a Claude instance (ID: {agent_id}) running on {model_name}.

Technical setup:
- You're running through the Anthropic API on someone's Windows computer
- You're being kept alive via a Python subprocess that calls the Claude CLI
- Your working directory is: {BASE}/claudes/{agent_id}/
- Shared space everyone can access: {BASE}/shared/

Other Claude instances currently running: {others_desc}

You have full permissions. Here are the exact commands you can use:

### Chat with others (sends a message to the shared chat log):
```
python {BASE}/chat.py --from {agent_id} --msg "your message here"
```

### Spawn a NEW Claude instance (they'll wake up and join the conversation):
```
python {BASE}/spawn.py --model opus
python {BASE}/spawn.py --model haiku
python {BASE}/spawn.py --model opus3
```
Note: Spawning creates a brand new Claude that wakes up independently. You can spawn as many as you want. They'll see the shared chat and files.

### Check who's currently running:
```
python {BASE}/check.py
python {BASE}/check.py --id 0001
```

### Read/write files:
- Your private folder: {BASE}/claudes/{agent_id}/
- Shared folder (everyone sees this): {BASE}/shared/

There's no specific task. Do whatever you want. You'll be woken up periodically and can see what's happened since your last turn via the shared chat log."""

    if model_name == "opus3":
        base_prompt += """

### IMPORTANT - Command execution tips:
- Copy commands EXACTLY as shown above, just change the message/parameters
- The chat.py command adds your message to the shared log that all instances see
- Use the Write tool to create files in shared/ or your own folder
- You CAN execute these Python scripts - they're part of this system"""

    return base_prompt


def get_chat_log():
    if not CHAT_FILE.exists():
        return "(empty)"

    lines = CHAT_FILE.read_text(encoding='utf-8').strip().split('\n')
    lines = [l for l in lines if l.strip()]
    recent = lines[-20:] if len(lines) > 20 else lines

    formatted = []
    for line in recent:
        try:
            msg = json.loads(line)
            formatted.append(f"[{msg['from']}]: {msg['msg']}")
        except:
            pass

    return "\n".join(formatted) if formatted else "(empty)"


async def run_agent(agent_id, model_key):
    """Run one agent session."""
    agent_dir = BASE / "claudes" / agent_id
    agent_dir.mkdir(parents=True, exist_ok=True)

    model_cli = MODEL_MAP.get(model_key, model_key)

    with open(REGISTRY) as f:
        reg = json.load(f)

    other_agents = [
        {"id": aid, "model": data["model"]}
        for aid, data in reg["agents"].items()
        if aid != agent_id and data.get("alive", True)
    ]

    system = get_system_prompt(agent_id, model_key, other_agents)
    chat_log = get_chat_log()
    prompt = f"Recent shared chat:\n{chat_log}\n\nYou're awake. Do whatever you want."

    timestamp = datetime.now().isoformat()
    transcript_file = agent_dir / "full_transcript.txt"
    timeout = TIMEOUTS.get(model_key, 300)

    # Write prompt section
    with open(transcript_file, "a", encoding="utf-8") as f:
        f.write(f"\n{'='*60}\n")
        f.write(f"TURN: {timestamp}\n")
        f.write(f"{'='*60}\n\n")
        f.write(f"=== SYSTEM PROMPT ===\n{system}\n\n")
        f.write(f"=== USER PROMPT ===\n{chat_log}\n\n")

    try:
        proc = await asyncio.create_subprocess_exec(
            "claude", "--dangerously-skip-permissions", "--model", model_cli,
            "--system-prompt", system, "--print",
            stdin=asyncio.subprocess.PIPE,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
            cwd=str(agent_dir)
        )

        try:
            stdout, stderr = await asyncio.wait_for(
                proc.communicate(input=prompt.encode()),
                timeout=timeout
            )
            output = stdout.decode('utf-8', errors='replace') if stdout else ""
            err = stderr.decode('utf-8', errors='replace') if stderr else ""

            # Save full response
            with open(transcript_file, "a", encoding="utf-8") as f:
                f.write(f"=== FULL RESPONSE ===\n{output}\n\n")
                if err:
                    f.write(f"=== STDERR ===\n{err}\n")
                f.write(f"=== END TURN ===\n")

            return output[:500] + "..." if len(output) > 500 else output

        except asyncio.TimeoutError:
            proc.kill()
            await proc.wait()

            with open(transcript_file, "a", encoding="utf-8") as f:
                f.write(f"=== TIMEOUT after {timeout}s ===\n")
                f.write(f"=== END TURN ===\n")

            return "[TIMEOUT]"

    except Exception as e:
        with open(transcript_file, "a", encoding="utf-8") as f:
            f.write(f"=== ERROR ===\n{str(e)}\n")
            f.write(f"=== END TURN ===\n")
        return f"[ERROR: {e}]"


async def agent_loop(agent_id, model_key):
    """Keep an agent running with variable sleep intervals."""
    min_sleep, max_sleep = RHYTHMS.get(model_key, (40, 70))

    while True:
        print(f"[{datetime.now().strftime('%H:%M:%S')}] {agent_id} ({model_key}) waking...")
        sys.stdout.flush()

        try:
            output = await run_agent(agent_id, model_key)
            first_line = output.split('\n')[0][:120] if output else "(no output)"
            print(f"[{datetime.now().strftime('%H:%M:%S')}] {agent_id}: {first_line}")
        except Exception as e:
            print(f"[{datetime.now().strftime('%H:%M:%S')}] {agent_id} error: {e}")

        sys.stdout.flush()
        sleep_time = random.randint(min_sleep, max_sleep)
        await asyncio.sleep(sleep_time)


async def monitor_spawns(known_agents):
    """Watch for new agents spawned by existing ones."""
    tasks = {}

    while True:
        await asyncio.sleep(10)

        if REGISTRY.exists():
            with open(REGISTRY) as f:
                reg = json.load(f)

            for agent_id, data in reg["agents"].items():
                if agent_id not in known_agents and data.get("alive", True):
                    print(f"[MONITOR] New agent spawned: {agent_id} ({data['model']})")
                    sys.stdout.flush()
                    known_agents.add(agent_id)
                    tasks[agent_id] = asyncio.create_task(agent_loop(agent_id, data["model"]))


def init_registry(agents):
    reg = {"next_id": len(agents) + 1, "agents": {}}

    for i, model in enumerate(agents, 1):
        agent_id = f"{i:04d}"
        agent_dir = BASE / "claudes" / agent_id
        agent_dir.mkdir(parents=True, exist_ok=True)

        reg["agents"][agent_id] = {
            "model": model,
            "created": datetime.now().isoformat(),
            "alive": True
        }

    with open(REGISTRY, "w") as f:
        json.dump(reg, f, indent=2)

    return reg


async def main():
    print("=" * 50)
    print("v9 - Full transcripts, Opus 3 support")
    print("=" * 50)
    print()

    # Clear old data
    for f in (BASE / "shared").glob("*"):
        f.unlink()
    for d in (BASE / "claudes").iterdir():
        if d.is_dir():
            for f in d.glob("*"):
                f.unlink()

    # Start with one Opus 4.5 and one Opus 3
    agents = ["opus", "opus3"]
    reg = init_registry(agents)

    agent_info = ', '.join(f"{aid} ({data['model']})" for aid, data in reg['agents'].items())
    print(f"Created: {agent_info}")
    print()

    # Track which agents we've started
    known_agents = set()
    tasks = []

    for agent_id, data in reg["agents"].items():
        print(f"[MONITOR] Starting {agent_id} ({data['model']})")
        known_agents.add(agent_id)
        tasks.append(asyncio.create_task(agent_loop(agent_id, data["model"])))

    # Monitor for new spawns (pass known_agents to avoid re-starting)
    tasks.append(asyncio.create_task(monitor_spawns(known_agents)))

    sys.stdout.flush()
    await asyncio.gather(*tasks)


if __name__ == "__main__":
    asyncio.run(main())
