from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Sequence

from .scenario import load_and_run


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run a Legacy Polity Model scenario."
    )
    parser.add_argument("scenario", type=Path, help="Path to a scenario JSON file")
    parser.add_argument(
        "--compact", action="store_true", help="Emit compact JSON instead of indented JSON"
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    result = load_and_run(args.scenario)
    print(
        json.dumps(
            result.to_dict(),
            ensure_ascii=False,
            indent=None if args.compact else 2,
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
