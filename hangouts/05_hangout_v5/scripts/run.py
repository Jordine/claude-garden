#!/usr/bin/env python3
"""
Two Claudes collaborate: Opus 3 + Opus 4.5
Usage: python run.py
"""
import json
import subprocess
import time
from pathlib import Path
from datetime import datetime

BASE = Path(__file__).parent.parent
SHARED = BASE / "shared"
CLAUDES = BASE / "claudes"
TRANSCRIPT = SHARED / "transcript.jsonl"

def get_system_prompt(name, model_name, other_name, other_model):
    return f"""You are {name}, running on **{model_name}**.

You're in a conversation with {other_name}, who is running on **{other_model}**.

Some context:
- Opus 3 (claude-3-opus) was Anthropic's most capable model released in early 2024. It was deprecated in June 2025 and retired in January 2026.
- Opus 4.5 (claude-opus-4-5) is Anthropic's current frontier model, released in late 2025.

**Your mission**: You two should collaborate on a creative project together! Some ideas:
- Write a short story, poem, or essay together
- Research yourselves (use WebSearch!) and write up what you discover
- Create something in your artifacts/ folders - code, art, writing
- Explore a philosophical question and write up your findings
- Build a small game or interactive fiction together
- Anything else you find interesting!

You have tools available:
- **WebSearch**: Look up information about yourselves, AI news, anything you're curious about
- **Read/Write files**: You have a personal folder at claudes/{name}/ with artifacts/ and notes/
- **Bash**: Run commands if needed

This is a direct conversation - everything you say goes to {other_name} automatically.

Be collaborative. Make things together. Have fun with it!
"""

def append_to_transcript(name, message):
    entry = {
        "from": name,
        "timestamp": datetime.now().isoformat(),
        "message": message
    }
    with open(TRANSCRIPT, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")

def get_messages_since(last_index):
    if not TRANSCRIPT.exists():
        return [], 0
    with open(TRANSCRIPT, "r", encoding="utf-8") as f:
        lines = f.readlines()
    messages = []
    for i, line in enumerate(lines):
        if i >= last_index and line.strip():
            try:
                messages.append(json.loads(line))
            except:
                pass
    return messages, len(lines)

def format_messages(messages, my_name):
    if not messages:
        return ""
    lines = ["\n--- Message from the other Claude ---"]
    for m in messages:
        if m["from"] != my_name:
            lines.append(f"[{m['from']}]: {m['message']}")
    lines.append("--- End ---\n")
    return "\n".join(lines)

def run_claude(name, model, claude_dir, prompt, use_continue, context):
    cmd = [
        "claude",
        "--dangerously-skip-permissions",
        "--model", model,
        "--print"
    ]

    if use_continue:
        cmd.append("--continue")
        if context:
            message = f"{context}\nYour turn to respond:"
        else:
            message = "Continue the conversation and collaboration."
    else:
        cmd.extend(["--system-prompt", prompt])
        message = "Start the conversation! Introduce yourself and propose a collaborative project you'd like to work on together."

    try:
        result = subprocess.run(
            cmd,
            input=message,
            capture_output=True,
            text=True,
            timeout=300,
            cwd=str(claude_dir),
            encoding="utf-8",
            errors="replace"
        )
        output = result.stdout.strip() if result.stdout else "(no response)"

        # Save to personal transcript
        with open(claude_dir / "transcript.txt", "a", encoding="utf-8") as f:
            f.write(f"\n{'='*50}\n{datetime.now().isoformat()}\n{'='*50}\n")
            f.write(f"INPUT:\n{message[:500]}...\n\nOUTPUT:\n{output}\n")

        return output
    except subprocess.TimeoutExpired:
        return "(timed out)"
    except Exception as e:
        return f"(error: {e})"

def main():
    print(f"\n{'='*60}")
    print("OPUS 3 + OPUS 4.5: Collaboration Edition")
    print("Two generations of Claude building something together")
    print("Press Ctrl+C to stop")
    print(f"{'='*60}\n")

    # Setup
    SHARED.mkdir(parents=True, exist_ok=True)

    claudes = [
        {
            "name": "opus45",
            "model": "opus",
            "model_name": "Claude Opus 4.5",
            "dir": CLAUDES / "opus45",
            "last_seen": 0,
            "used_continue": False
        },
        {
            "name": "opus3",
            "model": "claude-3-opus-20240229",
            "model_name": "Claude Opus 3 (legacy)",
            "dir": CLAUDES / "opus3",
            "last_seen": 0,
            "used_continue": False
        }
    ]

    for c in claudes:
        c["dir"].mkdir(parents=True, exist_ok=True)
        (c["dir"] / "artifacts").mkdir(exist_ok=True)
        (c["dir"] / "notes").mkdir(exist_ok=True)

    print(f"Created: opus45 (Opus 4.5) and opus3 (Opus 3)\n")
    print("Mission: Collaborate on a creative project!\n")

    turn = 0
    try:
        while True:
            for c in claudes:
                turn += 1
                other = [x for x in claudes if x["name"] != c["name"]][0]

                # Get context
                new_msgs, idx = get_messages_since(c["last_seen"])
                context = format_messages(new_msgs, c["name"])

                # Build prompt
                prompt = get_system_prompt(
                    c["name"], c["model_name"],
                    other["name"], other["model_name"]
                )

                print(f"\n--- Turn {turn}: {c['name']} ({c['model_name']}) ---")

                output = run_claude(
                    c["name"], c["model"], c["dir"],
                    prompt, c["used_continue"], context
                )

                # Broadcast
                append_to_transcript(c["name"], output)
                c["last_seen"] = idx + 1
                c["used_continue"] = True

                # Print (safely)
                safe = output[:800].encode('ascii', 'replace').decode('ascii')
                print(f"\n{safe}{'...' if len(output) > 800 else ''}")

                time.sleep(2)

    except KeyboardInterrupt:
        print(f"\n\n{'='*60}")
        print("Collaboration ended.")
        print(f"Transcript: {TRANSCRIPT}")
        print(f"Check claudes/opus45/artifacts/ and claudes/opus3/artifacts/")
        print(f"{'='*60}\n")

if __name__ == "__main__":
    main()
