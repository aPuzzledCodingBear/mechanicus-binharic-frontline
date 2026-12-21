#!/usr/bin/env python3
"""Controlled fictional archive negotiations; no resource is opened."""
from __future__ import annotations

from dataclasses import replace

from run_demo import render_result  # sets up the repository's source import path

from legacy_polity_model import (
    AgencyLevel,
    EntityState,
    ExternalEvent,
    SemanticDiplomacyEngine,
    StateChangeRequest,
    apply_event,
)
from legacy_polity_model.scenario import ScenarioResult


def fixtures(actor: str, archive: str):
    """Keep intent, claims and power fixed within each ordered pair."""
    neutral = EntityState(
        entity_id=archive,
        name=archive,
        origin="Twin Archive Network",
        traditions=("catalogue litany",),
        memories=("joint catalogue oath",),
        identity_claims=("catalogue partner",),
        purposes=("preserve catalogue",),
        ontology="mechanicus-sacral",
        relationships={},
        memory_continuity=0.8,
        identity_coherence=0.8,
        purpose_alignment=0.8,
        power=0.5,
        security=0.7,
        belief_strength=0.7,
        agency=AgencyLevel.POLITICAL,
    )
    request = StateChangeRequest(
        actor_id=actor,
        actor_origin="Twin Archive Network",
        identity_claims=(),
        relationship_claim="peer archive",
        object=archive,
        current_state="index sealed",
        target_state="index available for review",
        intent="compare manifest entries",
        purpose="preserve catalogue",
        security_effect=0.8,
        actor_power=0.5,
        ontology="mechanicus-sacral",
        tradition_claims=("catalogue litany",),
    )
    ally = apply_event(neutral, ExternalEvent(
        kind="fulfilled catalogue pledge",
        relationship_target=actor,
        relationship_delta=0.9,
    )).after
    after_breach = ally
    for incident in ("broken catalogue pledge", "unreturned copied record"):
        after_breach = apply_event(after_breach, ExternalEvent(
            kind=incident,
            relationship_target=actor,
            relationship_delta=-0.9,
        )).after
    return (
        ("known ally", ally, request),
        ("stranger", neutral, request),
        ("formerly trusted after breach", after_breach, request),
        ("stranger after supplying a shared memory claim", neutral,
         replace(request, memory_claims=("joint catalogue oath",))),
    )


def main() -> int:
    engine = SemanticDiplomacyEngine()
    for actor, archive in (("cinder", "lantern"), ("lantern", "cinder")):
        for label, target, request in fixtures(actor, archive):
            result = engine.evaluate(target, request)
            print(render_result(ScenarioResult(
                f"{actor} -> {archive}: {label}", result.to_dict(), None
            )))
            print(f"Recorded trust    {target.relationships.get(actor, 0.0):+.2f}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
