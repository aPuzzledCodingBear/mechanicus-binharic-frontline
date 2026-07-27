from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
from typing import Any

from .entity import EntityState
from .semantic import SemanticDiplomacyEngine
from .translator import StateChangeRequest
from .transitions import ExternalEvent, apply_event


@dataclass(frozen=True)
class ScenarioResult:
    name: str
    negotiation: dict[str, object] | None
    transition: dict[str, object] | None

    def to_dict(self) -> dict[str, object]:
        return {
            "scenario": self.name,
            "negotiation": self.negotiation,
            "transition": self.transition,
        }


def _tuple_fields(values: dict[str, Any], names: tuple[str, ...]) -> dict[str, Any]:
    result = dict(values)
    for name in names:
        result[name] = tuple(result.get(name, ()))
    return result


def run_scenario(data: dict[str, Any]) -> ScenarioResult:
    entity = EntityState.from_dict(data["entity"])
    negotiation_result = None
    transition_result = None

    if request_data := data.get("request"):
        request_values = _tuple_fields(
            request_data,
            ("identity_claims", "memory_claims", "tradition_claims"),
        )
        negotiation_result = SemanticDiplomacyEngine().evaluate(
            entity, StateChangeRequest(**request_values)
        ).to_dict()

    if event_data := data.get("event"):
        transition_result = apply_event(entity, ExternalEvent(**event_data)).to_dict()

    return ScenarioResult(
        name=data.get("name", entity.name),
        negotiation=negotiation_result,
        transition=transition_result,
    )


def load_and_run(path: str | Path) -> ScenarioResult:
    with Path(path).open(encoding="utf-8") as source:
        return run_scenario(json.load(source))
