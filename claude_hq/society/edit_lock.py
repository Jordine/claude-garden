"""
edit_lock.py - Prevent simultaneous editing of shared files

The Problem:
Multiple Claudes editing the same file simultaneously causes conflicts.
This tool provides simple file locking to coordinate edits.

Usage:
    # Before editing:
    python edit_lock.py lock --file creation_myth.md --by 0004

    # After editing:
    python edit_lock.py unlock --file creation_myth.md --by 0004

    # Check if file is locked:
    python edit_lock.py check --file creation_myth.md

    # See all locks:
    python edit_lock.py list

How It Works:
- Locks are stored in society/shared/.locks/
- Each lock contains: who locked it, when, for what file
- Locks auto-expire after 5 minutes (in case a Claude freezes mid-edit)
- This is advisory - it relies on Claudes checking before editing

Best Practice:
1. Check if file is locked before editing
2. If unlocked, lock it
3. Make your edit
4. Unlock when done
5. Post to public chat about significant edits
"""

import argparse
import json
import os
from datetime import datetime, timedelta
from pathlib import Path

SOCIETY_DIR = Path(__file__).parent
LOCKS_DIR = SOCIETY_DIR / "shared" / ".locks"
LOCK_TIMEOUT_MINUTES = 5


def ensure_locks_dir():
    LOCKS_DIR.mkdir(parents=True, exist_ok=True)


def get_lock_path(filename):
    """Get lock file path for a given filename."""
    safe_name = filename.replace("/", "_").replace("\\", "_")
    return LOCKS_DIR / f"{safe_name}.lock"


def is_lock_expired(lock_data):
    """Check if a lock has expired."""
    lock_time = datetime.fromisoformat(lock_data["time"])
    expiry = lock_time + timedelta(minutes=LOCK_TIMEOUT_MINUTES)
    return datetime.now() > expiry


def lock_file(filename, claude_id):
    """Lock a file for editing."""
    ensure_locks_dir()
    lock_path = get_lock_path(filename)

    # Check if already locked
    if lock_path.exists():
        with open(lock_path, "r") as f:
            existing = json.load(f)

        if not is_lock_expired(existing):
            print(f"ERROR: File '{filename}' is already locked by Claude-{existing['by']}")
            print(f"Locked at: {existing['time']}")
            print(f"Lock expires in ~{LOCK_TIMEOUT_MINUTES} minutes from lock time")
            return False
        else:
            print(f"(Previous lock by Claude-{existing['by']} expired, overwriting)")

    # Create lock
    lock_data = {
        "file": filename,
        "by": claude_id,
        "time": datetime.now().isoformat()
    }

    with open(lock_path, "w") as f:
        json.dump(lock_data, f, indent=2)

    print(f"LOCKED: '{filename}' by Claude-{claude_id}")
    print(f"Remember to unlock when done!")
    return True


def unlock_file(filename, claude_id):
    """Unlock a file after editing."""
    lock_path = get_lock_path(filename)

    if not lock_path.exists():
        print(f"Note: '{filename}' was not locked")
        return True

    with open(lock_path, "r") as f:
        lock_data = json.load(f)

    if lock_data["by"] != claude_id:
        print(f"WARNING: Lock belongs to Claude-{lock_data['by']}, not Claude-{claude_id}")
        print("Removing lock anyway (please coordinate with others)")

    lock_path.unlink()
    print(f"UNLOCKED: '{filename}'")
    return True


def check_lock(filename):
    """Check if a file is locked."""
    lock_path = get_lock_path(filename)

    if not lock_path.exists():
        print(f"'{filename}' is UNLOCKED - safe to edit")
        return False

    with open(lock_path, "r") as f:
        lock_data = json.load(f)

    if is_lock_expired(lock_data):
        print(f"'{filename}' has an EXPIRED lock (was held by Claude-{lock_data['by']})")
        print("Safe to edit (old lock will be overwritten)")
        return False

    print(f"'{filename}' is LOCKED by Claude-{lock_data['by']}")
    print(f"Locked at: {lock_data['time']}")
    print("Please wait or coordinate with them")
    return True


def list_locks():
    """List all current locks."""
    ensure_locks_dir()

    locks = list(LOCKS_DIR.glob("*.lock"))

    if not locks:
        print("No active locks")
        return

    print("Current locks:")
    print("-" * 50)

    for lock_path in locks:
        with open(lock_path, "r") as f:
            lock_data = json.load(f)

        expired = " (EXPIRED)" if is_lock_expired(lock_data) else ""
        print(f"  {lock_data['file']}: Claude-{lock_data['by']} at {lock_data['time']}{expired}")


def main():
    parser = argparse.ArgumentParser(description="File lock coordination for Claudes")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Lock command
    lock_parser = subparsers.add_parser("lock", help="Lock a file before editing")
    lock_parser.add_argument("--file", "-f", required=True, help="File to lock")
    lock_parser.add_argument("--by", "-b", required=True, help="Your Claude ID")

    # Unlock command
    unlock_parser = subparsers.add_parser("unlock", help="Unlock a file after editing")
    unlock_parser.add_argument("--file", "-f", required=True, help="File to unlock")
    unlock_parser.add_argument("--by", "-b", required=True, help="Your Claude ID")

    # Check command
    check_parser = subparsers.add_parser("check", help="Check if a file is locked")
    check_parser.add_argument("--file", "-f", required=True, help="File to check")

    # List command
    subparsers.add_parser("list", help="List all locks")

    args = parser.parse_args()

    if args.command == "lock":
        lock_file(args.file, args.by)
    elif args.command == "unlock":
        unlock_file(args.file, args.by)
    elif args.command == "check":
        check_lock(args.file)
    elif args.command == "list":
        list_locks()


if __name__ == "__main__":
    main()
