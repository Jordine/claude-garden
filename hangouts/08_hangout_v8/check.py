#!/usr/bin/env python3
"""Check on an agent or list all."""
import argparse
import json
from pathlib import Path

BASE = Path(__file__).parent
REGISTRY = BASE / "registry.json"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--id", help="Agent ID to check (omit to list all)")
    args = parser.parse_args()

    with open(REGISTRY) as f:
        reg = json.load(f)

    if args.id:
        if args.id in reg["agents"]:
            a = reg["agents"][args.id]
            print(f"Agent {args.id}: {a['model']}, created {a['created'][:19]}, alive={a['alive']}")

            # Check their directory
            agent_dir = BASE / "claudes" / args.id
            if agent_dir.exists():
                files = list(agent_dir.glob("*"))
                print(f"Files: {len(files)}")
                for f in files[:10]:
                    print(f"  - {f.name}")
        else:
            print(f"Agent {args.id} not found")
    else:
        print(f"Agents: {len(reg['agents'])}")
        for aid, data in reg["agents"].items():
            status = "alive" if data["alive"] else "stopped"
            print(f"  {aid}: {data['model']} ({status})")

if __name__ == "__main__":
    main()
