from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from .entity import EntityState, LifecycleState


class TransitionKind(str, Enum):
    MAINTAIN = "maintain"
    ADAPT = "adapt"
    DIVERGENT_SUCCESSOR = "divergent_successor"
    SCHISM = "schism"
    MERGE = "merge"
    IDENTITY_REPLACEMENT = "identity_replacement"
    COLLAPSE = "collapse"
    ONTOLOGY_SHIFT = "ontology_shift"


@dataclass(frozen=True)
class ExternalEvent:
    kind: str
    intensity: float = 0.0
    memory_loss: float = 0.0
    identity_pressure: float = 0.0
    purpose_delta: float = 0.0
    security_shock: float = 0.0
    power_delta: float = 0.0
    belief_delta: float = 0.0
    relationship_target: str | None = None
    relationship_delta: float = 0.0
    ontology_override: str | None = None

    def __post_init__(self) -> None:
        for name in (
            "intensity",
            "memory_loss",
            "identity_pressure",
            "security_shock",
        ):
            value = getattr(self, name)
            if not 0.0 <= value <= 1.0:
                raise ValueError(f"{name} must be between 0 and 1")
        for name in (
            "purpose_delta",
            "power_delta",
            "belief_delta",
            "relationship_delta",
        ):
            value = getattr(self, name)
            if not -1.0 <= value <= 1.0:
                raise ValueError(f"{name} must be between -1 and 1")


@dataclass(frozen=True)
class TransitionResult:
    before: EntityState
    after: EntityState
    kind: TransitionKind
    continuity_before: float
    continuity_after: float
    reasons: tuple[str, ...]

    def to_dict(self) -> dict[str, object]:
        return {
            "transition": self.kind.value,
            "continuity_before": round(self.continuity_before, 4),
            "continuity_after": round(self.continuity_after, 4),
            "reasons": list(self.reasons),
            "state": self.after.to_dict(),
        }


def clamp(value: float, lower: float = 0.0, upper: float = 1.0) -> float:
    return min(upper, max(lower, value))


def relationship_support(entity: EntityState) -> float:
    if not entity.relationships:
        return 0.5
    normalized = [(value + 1.0) / 2.0 for value in entity.relationships.values()]
    return sum(normalized) / len(normalized)


def continuity_score(entity: EntityState) -> float:
    return (
        0.30 * entity.identity_coherence
        + 0.25 * entity.memory_continuity
        + 0.20 * entity.purpose_alignment
        + 0.15 * relationship_support(entity)
        + 0.10 * entity.security
    )


def _classify(
    before: EntityState,
    after: EntityState,
    event: ExternalEvent,
    score: float,
) -> tuple[TransitionKind, LifecycleState, list[str]]:
    reasons: list[str] = []
    if event.ontology_override and event.ontology_override != before.ontology:
        reasons.append("the event explicitly changed the entity ontology")
        return TransitionKind.ONTOLOGY_SHIFT, LifecycleState.ADAPTING, reasons
    if (
        after.identity_coherence < 0.35
        and event.belief_delta > 0.15
        and after.belief_strength > before.belief_strength
    ):
        reasons.append("identity coherence fell while a replacement belief strengthened")
        return TransitionKind.IDENTITY_REPLACEMENT, LifecycleState.REPLACED, reasons
    if score < 0.25 and after.power < 0.25:
        reasons.append("both continuity and effective power fell below survival thresholds")
        return TransitionKind.COLLAPSE, LifecycleState.COLLAPSED, reasons
    if after.identity_coherence < 0.42 and relationship_support(after) < 0.4:
        reasons.append("low identity coherence combined with a hostile relationship network")
        return TransitionKind.SCHISM, LifecycleState.SCHISM, reasons
    if (
        after.identity_coherence >= 0.65
        and after.memory_continuity >= 0.65
        and relationship_support(after) < 0.35
    ):
        reasons.append("internal continuity survived while external recognition was lost")
        return (
            TransitionKind.DIVERGENT_SUCCESSOR,
            LifecycleState.ACTIVE,
            reasons,
        )
    if score >= 0.72 and event.intensity < 0.45:
        reasons.append("continuity remained high under a limited shock")
        return TransitionKind.MAINTAIN, LifecycleState.ACTIVE, reasons
    reasons.append("the entity retained continuity by changing its operating pattern")
    return TransitionKind.ADAPT, LifecycleState.ADAPTING, reasons


def apply_event(entity: EntityState, event: ExternalEvent) -> TransitionResult:
    before_score = continuity_score(entity)
    relationships = dict(entity.relationships)
    if event.relationship_target:
        previous = relationships.get(event.relationship_target, 0.0)
        relationships[event.relationship_target] = clamp(
            previous + event.relationship_delta, -1.0, 1.0
        )

    security = clamp(entity.security - event.security_shock)
    threat_reinforcement = event.security_shock * entity.belief_strength * 0.25
    belief = clamp(entity.belief_strength + event.belief_delta + threat_reinforcement)
    identity_buffer = belief * 0.08 if event.identity_pressure > 0 else 0.0

    provisional = entity.with_updates(
        relationships=relationships,
        memory_continuity=clamp(entity.memory_continuity - event.memory_loss),
        identity_coherence=clamp(
            entity.identity_coherence - event.identity_pressure + identity_buffer
        ),
        purpose_alignment=clamp(entity.purpose_alignment + event.purpose_delta),
        power=clamp(entity.power + event.power_delta),
        security=security,
        belief_strength=belief,
        ontology=event.ontology_override or entity.ontology,
        lifecycle=LifecycleState.STRESSED if event.intensity >= 0.45 else entity.lifecycle,
    )
    after_score = continuity_score(provisional)
    kind, lifecycle, reasons = _classify(entity, provisional, event, after_score)
    after = provisional.with_updates(lifecycle=lifecycle)
    return TransitionResult(
        before=entity,
        after=after,
        kind=kind,
        continuity_before=before_score,
        continuity_after=after_score,
        reasons=tuple(reasons),
    )
