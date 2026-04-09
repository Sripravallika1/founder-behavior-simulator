"""CLI for founder-behavior-simulator."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .core import simulate_behavior


def build_parser() -> argparse.ArgumentParser:
    """Build command line parser."""
    parser = argparse.ArgumentParser(description="Simulate founder behavior in startup scenarios.")
    parser.add_argument("--input", type=Path, required=True, help="Path to JSON with profile and scenario.")
    parser.add_argument("--output", type=Path, help="Optional output JSON path.")
    return parser


def main() -> None:
    """Run CLI simulation."""
    args = build_parser().parse_args()
    payload = json.loads(args.input.read_text(encoding="utf-8"))

    profile = str(payload["profile"])
    scenario = dict(payload["scenario"])
    result = simulate_behavior(profile=profile, scenario=scenario).to_dict()

    content = json.dumps(result, indent=2)
    if args.output:
        args.output.write_text(content + "\n", encoding="utf-8")
    else:
        print(content)


if __name__ == "__main__":
    main()
