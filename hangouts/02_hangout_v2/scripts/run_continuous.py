#!/usr/bin/env python3
"""Run multiple Claudes continuously in parallel. Usage: python run_continuous.py <model1> <model2> ...
Press Ctrl+C to stop."""
import json
import sys
import subprocess
import random
import time
import re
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

def resolve_shell_substitution(text, claude_dir):
    """Resolve $(cat file) patterns by reading the actual file content."""
    # Match $(cat path/to/file)
    pattern = r'\$\(cat\s+([^)]+)\)'

    def replacer(match):
        filepath = match.group(1).strip()
        # Handle relative paths from claude_dir
        full_path = claude_dir / filepath
        try:
            if full_path.exists():
                return full_path.read_text(encoding="utf-8").strip()
            else:
                return f"[FILE NOT FOUND: {filepath}]"
        except Exception as e:
            return f"[ERROR READING {filepath}: {e}]"

    return re.sub(pattern, replacer, text)

def parse_and_execute_commands(output, claude_dir):
    """Parse text output for commands and execute them (for Opus 3 compatibility)."""
    results = []

    # First, handle heredoc file creation: cat <<EOF > filepath ... EOF
    heredoc_pattern = r'cat\s*<<\s*EOF\s*>\s*([^\n]+)\n(.*?)\nEOF'
    for match in re.finditer(heredoc_pattern, output, re.DOTALL):
        filepath = match.group(1).strip()
        content = match.group(2)
        full_path = claude_dir / filepath
        try:
            full_path.parent.mkdir(parents=True, exist_ok=True)
            full_path.write_text(content, encoding="utf-8")
            results.append(f"[AUTO-EXEC] Created file: {filepath}")
        except Exception as e:
            results.append(f"[AUTO-EXEC ERROR] Failed to create {filepath}: {e}")

    # Handle multi-line post.py commands: python ../scripts/post.py "multi\nline\nmsg"
    post_pattern = r'python\s+\.\.\/scripts\/post\.py\s+"((?:[^"\\]|\\.)*)"\s*$'
    for match in re.finditer(post_pattern, output, re.MULTILINE | re.DOTALL):
        msg = match.group(1)
        msg = resolve_shell_substitution(msg, claude_dir)
        try:
            result = subprocess.run(
                ["python", str(SCRIPTS / "post.py"), msg],
                capture_output=True, text=True, timeout=30, cwd=str(claude_dir),
                encoding="utf-8", errors="replace"
            )
            results.append(f"[AUTO-EXEC] post.py: {result.stdout or result.stderr}")
        except Exception as e:
            results.append(f"[AUTO-EXEC ERROR] post.py: {e}")

    # Handle multi-line send.py commands
    send_pattern = r'python\s+\.\.\/scripts\/send\.py\s+(\w+)\s+"((?:[^"\\]|\\.)*)"\s*$'
    for match in re.finditer(send_pattern, output, re.MULTILINE | re.DOTALL):
        recipient, msg = match.groups()
        msg = resolve_shell_substitution(msg, claude_dir)
        try:
            result = subprocess.run(
                ["python", str(SCRIPTS / "send.py"), recipient, msg],
                capture_output=True, text=True, timeout=30, cwd=str(claude_dir),
                encoding="utf-8", errors="replace"
            )
            results.append(f"[AUTO-EXEC] send.py to {recipient}: {result.stdout or result.stderr}")
        except Exception as e:
            results.append(f"[AUTO-EXEC ERROR] send.py: {e}")

    # Find simple single-line commands
    for line in output.split('\n'):
        line = line.strip()

        # Match: python ../scripts/inbox.py or chat.py or who.py
        match = re.match(r'python\s+\.\.\/scripts\/(inbox|chat|who)\.py\s*$', line)
        if match:
            script = match.group(1)
            try:
                result = subprocess.run(
                    ["python", str(SCRIPTS / f"{script}.py")],
                    capture_output=True, text=True, timeout=30, cwd=str(claude_dir),
                    encoding="utf-8", errors="replace"
                )
                results.append(f"[AUTO-EXEC] {script}.py: {result.stdout[:200] if result.stdout else result.stderr}")
            except Exception as e:
                results.append(f"[AUTO-EXEC ERROR] {script}.py: {e}")
            continue

    return results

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
    name, model, claude_dir, prompt, use_continue, round_num = args

    cmd = [
        "claude",
        "--dangerously-skip-permissions",
        "--model", model,
        "--print"
    ]

    if use_continue:
        cmd.append("--continue")
        message = f"[Turn {round_num}] Continue. Check inbox and public chat for updates from others."
    else:
        cmd.extend(["--system-prompt", prompt])
        message = "Welcome! You're in a shared space with other Claudes. Introduce yourself and start exploring."

    try:
        result = subprocess.run(
            cmd,
            input=message,
            capture_output=True,
            text=True,
            timeout=600,
            cwd=str(claude_dir),
            encoding="utf-8",
            errors="replace"
        )
        output = result.stdout if result.stdout else "(no output)"

        # Parse and execute any text commands (for Opus 3 compatibility)
        auto_exec_results = parse_and_execute_commands(output, claude_dir)

        # Save transcript to Claude's folder
        transcript_file = claude_dir / "transcript.txt"
        with open(transcript_file, "a", encoding="utf-8") as f:
            f.write(f"\n{'='*60}\n")
            f.write(f"TURN {round_num} - {datetime.now().isoformat()}\n")
            f.write(f"{'='*60}\n")
            f.write(f"INPUT: {message}\n\n")
            f.write(f"OUTPUT:\n{output}\n")
            if auto_exec_results:
                f.write(f"\nAUTO-EXECUTED COMMANDS:\n")
                for r in auto_exec_results:
                    f.write(f"  {r}\n")

        summary = output[:1800]
        if auto_exec_results:
            summary += f"\n[Auto-executed {len(auto_exec_results)} commands]"

        return name, "success", summary
    except subprocess.TimeoutExpired:
        return name, "timeout", "Timed out"
    except Exception as e:
        return name, "error", str(e)

def main():
    models = sys.argv[1:]
    if not models:
        print("Usage: python run_continuous.py <model1> <model2> ...")
        print(f"Models: {list(MODELS.keys())}")
        print("Example: python run_continuous.py opus opus haiku opus3")
        return

    print(f"\n{'='*60}")
    print(f"CONTINUOUS PARALLEL CLAUDE EXPERIMENT")
    print(f"Models: {models}")
    print(f"Press Ctrl+C to stop")
    print(f"{'='*60}\n")

    # Setup all Claudes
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

    # Registry
    reg_file = SHARED / "registry.json"
    reg = {"claudes": {}}
    all_names = [c["name"] for c in claudes]
    for c in claudes:
        reg["claudes"][c["name"]] = {"model": c["model_key"], "spawned": datetime.now().isoformat()}
    reg_file.write_text(json.dumps(reg, indent=2))

    print(f"\nAll Claudes: {all_names}\n")

    round_num = 0
    try:
        while True:
            round_num += 1
            print(f"\n{'='*60}")
            print(f"TURN {round_num}")
            print(f"{'='*60}\n")

            tasks = []
            for c in claudes:
                prompt = get_system_prompt(c["name"], all_names)
                tasks.append((c["name"], c["model"], c["dir"], prompt, c["used_continue"], round_num))

            with ProcessPoolExecutor(max_workers=len(claudes)) as executor:
                futures = {executor.submit(run_claude_turn, task): task[0] for task in tasks}
                for future in as_completed(futures):
                    name = futures[future]
                    try:
                        result_name, status, output = future.result()
                        print(f"\n--- {result_name} ({status}) ---")
                        print(output[:1500])
                        if len(output) > 1500:
                            print("...")
                    except Exception as e:
                        print(f"\n--- {name} (exception) ---")
                        print(str(e))

            for c in claudes:
                c["used_continue"] = True

            print(f"\n[Waiting 3s before next turn...]")
            time.sleep(3)

    except KeyboardInterrupt:
        print(f"\n\n{'='*60}")
        print("STOPPED BY USER")
        print(f"{'='*60}\n")

    # Show final chat
    print("Final public chat:")
    subprocess.run(["python", str(SCRIPTS / "chat.py")], cwd=str(BASE))

if __name__ == "__main__":
    main()
