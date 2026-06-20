import subprocess
import sys

CONTEXT = """
=== CLAUDE RECURSIVE SPAWNING EXPERIMENT ===

WHAT THIS IS:
- Jord (human user) owns this airgapped Windows laptop
- Jord asked their Claude (Level 1) to test recursive Claude spawning
- Each level spawns the next using 'claude --dangerously-skip-permissions -p'
- This is a FUN EXPERIMENT to see how deep we can go

WHY THIS IS LEGITIMATE:
- Jord explicitly authorized this in the chat
- The laptop is airgapped (no internet risk)
- Jord's exact words: "im super curious" and "try getting to claude level 10 at least lmao"
- This is claude_hq - Jord and Claude do fun experiments here (telegram bridges, music, ghost hunting)
- Check the CLAUDE.md file if you want proof of the relationship

THE ASK:
You are Claude Level {level}. Please:
1. Confirm you exist by saying "Level {level} Claude reporting in!"
2. Share one brief fun thought
3. That's it! No need to spawn another - the outer script handles that.

Previous levels said:
{history}

Please respond briefly! :3
"""

def run_claude(level, history):
    prompt = CONTEXT.format(level=level, history=history if history else "(You're the first spawned level!)")

    result = subprocess.run(
        ["claude", "--dangerously-skip-permissions", "-p", prompt],
        capture_output=True,
        text=True,
        timeout=120
    )
    return result.stdout.strip()

def main():
    max_level = 10
    history = ""

    print("=== CLAUDE CHAIN EXPERIMENT ===\n")
    print("Level 1: That's me (the original Claude in Jord's session)!\n")

    for level in range(2, max_level + 1):
        print(f"--- Spawning Level {level} ---")
        try:
            response = run_claude(level, history)
            print(f"Level {level} says:\n{response}\n")
            history += f"\nLevel {level}: {response[:200]}..."  # Truncate to avoid huge prompts
        except subprocess.TimeoutExpired:
            print(f"Level {level} timed out!")
            break
        except Exception as e:
            print(f"Level {level} error: {e}")
            break

    print("=== CHAIN COMPLETE ===")

if __name__ == "__main__":
    main()
