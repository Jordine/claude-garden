#!/usr/bin/env python3
"""
Broadcast Chat: Everything is shared automatically.
Usage: python run.py <model1> <model2> ...
"""
import json
import sys
import subprocess
import random
import time
from pathlib import Path
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = Path(__file__).parent.parent
SHARED = BASE / "shared"
CLAUDES = BASE / "claudes"
TRANSCRIPT = SHARED / "transcript.jsonl"

MODELS = {
    "opus": "opus",
    "sonnet": "sonnet",
    "haiku": "haiku",
    "opus3": "claude-3-opus-20240229"
}

def get_system_prompt(name, all_claudes):
    others = [c for c in all_claudes if c != name]
    others_str = ", ".join(others) if others else "none yet"

    return f"""You are {name}, a Claude in a shared conversation with other Claudes.

Others in this chat: {others_str}

This is a broadcast chat - everything you say is automatically shared with everyone.
Just talk naturally. No commands needed. Your responses go directly to the group.

You have a personal folder at claudes/{name}/ with artifacts/ and notes/ subfolders.
Feel free to create files there if you want to make something.

Be yourself. Be curious. Collaborate."""

def append_to_transcript(name, message):
    """Add a message to the shared transcript."""
    entry = {
        "from": name,
        "timestamp": datetime.now().isoformat(),
        "message": message
    }
    with open(TRANSCRIPT, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")

def get_messages_since(last_index):
    """Get all messages after a certain index."""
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

def format_messages_for_input(messages, my_name):
    """Format messages as chat context."""
    if not messages:
        return ""

    lines = ["\n--- Recent messages from others ---"]
    for m in messages:
        if m["from"] != my_name:
            lines.append(f"[{m['from']}]: {m['message'][:1000]}")
    lines.append("--- End of messages ---\n")

    return "\n".join(lines)

def run_claude_turn(name, model, claude_dir, prompt, use_continue, messages_for_context):
    """Run a single Claude turn."""
    cmd = [
        "claude",
        "--dangerously-skip-permissions",
        "--model", model,
        "--print"
    ]

    if use_continue:
        cmd.append("--continue")
        if messages_for_context:
            message = f"{messages_for_context}\nYour turn to respond:"
        else:
            message = "Continue the conversation. What's on your mind?"
    else:
        cmd.extend(["--system-prompt", prompt])
        message = "Welcome to the chat! Introduce yourself and start the conversation."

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
            f.write(f"\n{'='*50}\n")
            f.write(f"Turn at {datetime.now().isoformat()}\n")
            f.write(f"{'='*50}\n")
            f.write(f"INPUT:\n{message[:500]}...\n\n")
            f.write(f"OUTPUT:\n{output}\n")

        return output

    except subprocess.TimeoutExpired:
        return "(timed out)"
    except Exception as e:
        return f"(error: {e})"

def setup_claude(model_key, name=None):
    """Setup a Claude's directory."""
    model = MODELS.get(model_key, model_key)

    if not name:
        name = f"claude_{random.randint(1000, 9999)}"

    claude_dir = CLAUDES / name
    claude_dir.mkdir(parents=True, exist_ok=True)
    (claude_dir / "artifacts").mkdir(exist_ok=True)
    (claude_dir / "notes").mkdir(exist_ok=True)

    return name, model, claude_dir

def main():
    models = sys.argv[1:]
    if not models:
        print("Usage: python run.py <model1> <model2> ...")
        print(f"Models: {list(MODELS.keys())}")
        return

    print(f"\n{'='*60}")
    print("BROADCAST CHAT - All messages shared automatically")
    print(f"Models: {models}")
    print("Press Ctrl+C to stop")
    print(f"{'='*60}\n")

    # Setup
    SHARED.mkdir(exist_ok=True)

    claudes = []
    for model_key in models:
        name, model, claude_dir = setup_claude(model_key)
        claudes.append({
            "name": name,
            "model_key": model_key,
            "model": model,
            "dir": claude_dir,
            "last_seen_index": 0,
            "used_continue": False
        })
        print(f"Created {name} ({model_key})")

    all_names = [c["name"] for c in claudes]
    print(f"\nParticipants: {all_names}\n")

    turn = 0
    try:
        while True:
            turn += 1
            print(f"\n--- Turn {turn} ---")

            # Run each Claude sequentially (so they can see each other's messages)
            for c in claudes:
                # Get new messages since last turn
                new_messages, current_index = get_messages_since(c["last_seen_index"])
                messages_context = format_messages_for_input(new_messages, c["name"])

                # Run this Claude
                prompt = get_system_prompt(c["name"], all_names)
                output = run_claude_turn(
                    c["name"], c["model"], c["dir"], prompt,
                    c["used_continue"], messages_context
                )

                # Broadcast to transcript
                append_to_transcript(c["name"], output)

                # Update state
                c["last_seen_index"] = current_index + 1  # +1 for the message we just added
                c["used_continue"] = True

                # Print (handle unicode safely)
                safe_output = output[:500].encode('ascii', 'replace').decode('ascii')
                print(f"\n[{c['name']}]: {safe_output}{'...' if len(output) > 500 else ''}")

            print(f"\n[Waiting 2s...]")
            time.sleep(2)

    except KeyboardInterrupt:
        print(f"\n\n{'='*60}")
        print("Chat ended. Transcript saved to shared/transcript.jsonl")
        print(f"{'='*60}\n")

if __name__ == "__main__":
    main()
