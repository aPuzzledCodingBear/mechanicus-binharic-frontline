#!/usr/bin/env python3
"""Run the repository's showcase scenarios with a human-readable summary."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys
from typing import Sequence


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
SOURCE_ROOT = REPOSITORY_ROOT / "src"
if str(SOURCE_ROOT) not in sys.path:
    sys.path.insert(0, str(SOURCE_ROOT))

from legacy_polity_model.scenario import ScenarioResult, load_and_run  # noqa: E402


DEFAULT_SCENARIOS = (
    REPOSITORY_ROOT / "examples" / "titan-awakening.json",
    REPOSITORY_ROOT / "examples" / "lost-forge-world.json",
)


def render_result(result: ScenarioResult) -> str:
    lines = [result.name, "=" * len(result.name)]

    if result.negotiation:
        negotiation = result.negotiation
        frame = negotiation["semantic_frame"]
        message = negotiation["protocol_message"]
        lines.extend(
            (
                f"Decision          {str(negotiation['decision']).upper()}",
                f"Semantic score    {float(negotiation['semantic_score']):.3f}",
                f"State request     {message['current_state']} -> {message['target_state']}",
                f"Power reading     {frame['power_evaluation']}",
                f"BSP integrity     {'VALID' if negotiation['integrity_valid'] else 'INVALID'}",
            )
        )
        reasons = negotiation.get("reasons") or negotiation.get("conditions") or ()
        if reasons:
            lines.append(f"Why               {reasons[0]}")

    if result.transition:
        transition = result.transition
        lines.extend(
            (
                f"Transition        {str(transition['transition']).upper()}",
                f"Continuity        {float(transition['continuity_before']):.3f} -> "
                f"{float(transition['continuity_after']):.3f}",
                f"Lifecycle         {transition['state']['lifecycle']}",
            )
        )
        reasons = transition.get("reasons") or ()
        if reasons:
            lines.append(f"Why               {reasons[0]}")

    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run the Mechanicus Binharic Frontline showcase."
    )
    parser.add_argument(
        "scenarios",
        nargs="*",
        type=Path,
        help="Optional scenario JSON files; defaults to both showcase scenarios.",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    scenario_paths = args.scenarios or DEFAULT_SCENARIOS
    print("MECHANICUS BINHARIC FRONTLINE / LIVE DEMO\n")
    for index, path in enumerate(scenario_paths):
        resolved = path if path.is_absolute() else Path.cwd() / path
        if index:
            print()
        print(render_result(load_and_run(resolved)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
