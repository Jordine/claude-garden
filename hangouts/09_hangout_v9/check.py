#!/usr/bin/env python3
"""Check on agents - list all or check specific one."""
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
            print(f"Agent {args.id}")
            print(f"  Model: {a['model']}")
            print(f"  Created: {a['created'][:19]}")
            print(f"  Status: {'alive' if a.get('alive', True) else 'stopped'}")

            agent_dir = BASE / "claudes" / args.id
            if agent_dir.exists():
                files = list(agent_dir.iterdir())
                print(f"  Files: {len(files)}")
                for f in files[:5]:
                    print(f"    - {f.name}")
        else:
            print(f"Agent {args.id} not found")
    else:
        print(f"Total agents: {len(reg['agents'])}")
        print()
        for aid, data in reg["agents"].items():
            status = "alive" if data.get("alive", True) else "stopped"
            print(f"  {aid}: {data['model']} ({status}) - created {data['created'][:19]}")

if __name__ == "__main__":
    main()
