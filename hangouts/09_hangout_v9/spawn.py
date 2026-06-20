#!/usr/bin/env python3
"""Spawn a new Claude agent that will wake up independently."""
import argparse
import json
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).parent
REGISTRY = BASE / "registry.json"

def main():
    parser = argparse.ArgumentParser(description="Spawn a new Claude instance")
    parser.add_argument("--model", choices=["opus", "sonnet", "haiku", "opus3"],
                        default="opus", help="Which model to use")
    args = parser.parse_args()

    with open(REGISTRY) as f:
        reg = json.load(f)

    agent_id = f"{reg['next_id']:04d}"
    agent_dir = BASE / "claudes" / agent_id
    agent_dir.mkdir(parents=True, exist_ok=True)

    reg["agents"][agent_id] = {
        "model": args.model,
        "created": datetime.now().isoformat(),
        "alive": True
    }
    reg["next_id"] += 1

    with open(REGISTRY, "w") as f:
        json.dump(reg, f, indent=2)

    print(f"Spawned new agent: {agent_id} ({args.model})")
    print(f"They will wake up shortly and join the conversation.")
    print(f"Their folder: {agent_dir}")

if __name__ == "__main__":
    main()
