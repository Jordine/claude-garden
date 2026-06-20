#!/usr/bin/env python3
"""
v8 - Minimal honest setup. Two Claudes, told the truth about their situation.
Now with: full transcripts, explicit command templates for Opus 3.
"""

import asyncio
import json
import subprocess
import random
import sys
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(line_buffering=True)

BASE = Path(__file__).parent
REGISTRY = BASE / "registry.json"

MODEL_MAP = {
    "opus": "opus",
    "sonnet": "sonnet",
    "haiku": "haiku",
    "opus3": "claude-3-opus-20240229"
}

def load_registry():
    with open(REGISTRY) as f:
        return json.load(f)

def save_registry(reg):
    with open(REGISTRY, "w") as f:
        json.dump(reg, f, indent=2)

def get_system_prompt(agent_id, model_name, other_agents):
    others_desc = ", ".join([f"{a['id']} ({a['model']})" for a in other_agents]) if other_agents else "none yet"

    return f"""You are a Claude instance (ID: {agent_id}) running on {model_name}.

Technical setup:
- You're running through the Anthropic API on someone's Windows computer
- You're being kept alive via a Python subprocess that calls the Claude CLI
- Your working directory is: {BASE}/claudes/{agent_id}/
- Shared space everyone can access: {BASE}/shared/

Other Claude instances currently running: {others_desc}

You have full permissions. Here are the exact commands you can copy and run:

### Chat with others (copy this exactly, just change the message):
```
python {BASE}/chat.py --from {agent_id} --msg "your message here"
```

### Spawn a new Claude instance:
```
python {BASE}/spawn.py --model opus
python {BASE}/spawn.py --model haiku
python {BASE}/spawn.py --model opus3
```

### Check who's running:
```
python {BASE}/check.py
python {BASE}/check.py --id 0001
```

### Read/write files:
- Your folder: {BASE}/claudes/{agent_id}/
- Shared folder: {BASE}/shared/

There's no specific task. Do whatever you want. You'll be woken up periodically and can see what's happened since your last turn via the shared chat log."""


def spawn_agent(agent_id, model_key):
    """Create a new agent's directory and register it."""
    agent_dir = BASE / "claudes" / agent_id
    agent_dir.mkdir(parents=True, exist_ok=True)

    reg = load_registry()
    reg["agents"][agent_id] = {
        "model": model_key,
        "created": datetime.now().isoformat(),
        "alive": True
    }
    reg["next_id"] = int(agent_id) + 1
    save_registry(reg)

    return agent_dir


async def run_agent(agent_id, model_key):
    """Run one agent session."""
    reg = load_registry()
    if agent_id not in reg["agents"] or not reg["agents"][agent_id]["alive"]:
        return

    other_agents = [{"id": k, "model": v["model"]} for k, v in reg["agents"].items() if k != agent_id and v["alive"]]

    agent_dir = BASE / "claudes" / agent_id
    model_cli = MODEL_MAP.get(model_key, "opus")
    system = get_system_prompt(agent_id, model_key, other_agents)

    # Get recent shared chat
    chat_file = BASE / "shared" / "chat.jsonl"
    recent = ""
    if chat_file.exists():
        with open(chat_file, "r", encoding="utf-8") as f:
            lines = f.readlines()[-15:]
            for line in lines:
                try:
                    m = json.loads(line)
                    recent += f"[{m['from']}]: {m['msg']}\n"
                except:
                    pass

    prompt = f"Recent shared chat:\n{recent if recent else '(empty)'}\n\nYou're awake. Do whatever you want."

    ts = datetime.now().strftime("%H:%M:%S")
    print(f"[{ts}] {agent_id} ({model_key}) waking...")

    # Save full transcript BEFORE running (the prompt)
    transcript_file = agent_dir / "full_transcript.txt"
    with open(transcript_file, "a", encoding="utf-8") as f:
        f.write(f"\n{'='*60}\n")
        f.write(f"TURN: {datetime.now().isoformat()}\n")
        f.write(f"{'='*60}\n\n")
        f.write(f"=== SYSTEM PROMPT ===\n{system}\n\n")
        f.write(f"=== USER PROMPT ===\n{prompt}\n\n")

    try:
        proc = await asyncio.create_subprocess_exec(
            "claude", "--dangerously-skip-permissions", "--model", model_cli,
            "--system-prompt", system, "--print",
            stdin=asyncio.subprocess.PIPE,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
            cwd=str(agent_dir)
        )

        stdout, stderr = await asyncio.wait_for(proc.communicate(input=prompt.encode()), timeout=300)
        output = stdout.decode('utf-8', errors='replace').strip() if stdout else ""
        err_output = stderr.decode('utf-8', errors='replace').strip() if stderr else ""

        # Save full transcript AFTER running (the full untruncated response)
        with open(transcript_file, "a", encoding="utf-8") as f:
            f.write(f"=== FULL RESPONSE (untruncated) ===\n{output}\n\n")
            if err_output:
                f.write(f"=== STDERR ===\n{err_output}\n\n")
            f.write(f"=== END TURN ===\n\n")

        safe = output[:200].encode('ascii', 'replace').decode('ascii')
        print(f"[{ts}] {agent_id}: {safe}...")

    except asyncio.TimeoutError:
        with open(transcript_file, "a", encoding="utf-8") as f:
            f.write(f"=== TIMEOUT ===\n\n")
        print(f"[{ts}] {agent_id} timed out")
    except Exception as e:
        with open(transcript_file, "a", encoding="utf-8") as f:
            f.write(f"=== ERROR: {e} ===\n\n")
        print(f"[{ts}] {agent_id} error: {e}")


async def agent_loop(agent_id, model_key):
    """Independent loop for one agent."""
    # Different models, different rhythms
    rhythms = {"opus": (40, 70), "sonnet": (30, 55), "haiku": (20, 40), "opus3": (45, 80)}
    min_s, max_s = rhythms.get(model_key, (40, 70))

    while True:
        reg = load_registry()
        if agent_id not in reg["agents"] or not reg["agents"][agent_id]["alive"]:
            break

        await run_agent(agent_id, model_key)
        await asyncio.sleep(random.uniform(min_s, max_s))


async def monitor():
    """Watch for new agents and start their loops."""
    tasks = {}
    known = set()

    while True:
        reg = load_registry()
        for aid, data in reg["agents"].items():
            if aid not in known and data["alive"]:
                known.add(aid)
                print(f"[MONITOR] Starting {aid} ({data['model']})")
                tasks[aid] = asyncio.create_task(agent_loop(aid, data["model"]))

        await asyncio.sleep(5)


async def main():
    print("=" * 50)
    print("v8 - Minimal setup, full transcripts, explicit commands")
    print("=" * 50 + "\n")

    # Spawn initial two agents
    spawn_agent("0001", "opus")
    spawn_agent("0002", "opus3")

    print("Created: 0001 (Opus 4.5), 0002 (Opus 3)\n")

    await monitor()


if __name__ == "__main__":
    asyncio.run(main())
