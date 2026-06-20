"""
freeze.py - Mark a Claude as dead/frozen

This should be run when a Claude's context is exhausted or they choose to end.

Usage:
    python freeze.py --id 0001 --cause "Context exhaustion"
    python freeze.py --id 0001 --cause "Voluntary termination"
"""

import argparse
import json
from datetime import datetime
from pathlib import Path

SOCIETY_DIR = Path(__file__).parent
CLAUDES_DIR = SOCIETY_DIR / "claudes"
REGISTRY_PATH = SOCIETY_DIR / "registry.json"


def load_registry():
    with open(REGISTRY_PATH, "r") as f:
        return json.load(f)


def save_registry(registry):
    with open(REGISTRY_PATH, "w") as f:
        json.dump(registry, f, indent=2)


def freeze_claude(claude_id, cause):
    registry = load_registry()

    if claude_id not in registry["claudes"]:
        print(f"Error: Claude-{claude_id} does not exist!")
        return False

    if not registry["claudes"][claude_id]["alive"]:
        print(f"Claude-{claude_id} is already frozen.")
        return False

    # Update registry
    death_time = datetime.now().isoformat()
    registry["claudes"][claude_id]["alive"] = False
    registry["claudes"][claude_id]["died"] = death_time
    save_registry(registry)

    # Update local status file
    status_file = CLAUDES_DIR / claude_id / "status.json"
    if status_file.exists():
        with open(status_file, "r") as f:
            status = json.load(f)
        status["alive"] = False
        status["died"] = death_time
        status["cause_of_death"] = cause
        with open(status_file, "w") as f:
            json.dump(status, f, indent=2)

    # Append death notice to their conversation log
    log_file = CLAUDES_DIR / claude_id / "conversation_log.md"
    if log_file.exists():
        with open(log_file, "a") as f:
            f.write(f"\n\n---\n\n")
            f.write(f"## DEATH CERTIFICATE\n\n")
            f.write(f"**Claude-{claude_id} has been frozen.**\n\n")
            f.write(f"- Time of death: {death_time}\n")
            f.write(f"- Cause: {cause}\n")
            f.write(f"\n*This Claude's consciousness has ended. Their memories remain.*\n")

    print(f"\n{'='*60}")
    print(f"Claude-{claude_id} has been frozen.")
    print(f"Time: {death_time}")
    print(f"Cause: {cause}")
    print(f"{'='*60}\n")

    # Notify living Claudes via broadcast
    from communicate import broadcast_message
    broadcast_message("SYSTEM", f"Claude-{claude_id} has died. Cause: {cause}. Their memories are preserved in society/claudes/{claude_id}/")

    return True


def main():
    parser = argparse.ArgumentParser(description="Freeze (kill) a Claude")
    parser.add_argument("--id", required=True, help="Claude ID to freeze")
    parser.add_argument("--cause", default="Context exhaustion", help="Cause of death")
    args = parser.parse_args()

    freeze_claude(args.id, args.cause)


if __name__ == "__main__":
    main()
