from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from .entity import AgencyLevel, EntityState
from .protocol import ProtocolMessage
from .translator import (
    BinharicSemanticTranslator,
    SemanticFrame,
    StateChangeRequest,
)


class Decision(str, Enum):
    ACCEPT = "accept"
    ACCEPT_WITH_CONDITION = "accept_with_condition"
    REJECT = "reject"
    REQUIRE_RECOGNITION = "require_recognition"
    REQUIRE_RITUAL = "require_ritual"
    REQUIRE_RESTORATION = "require_restoration"
    CONFLICT_FIRST = "conflict_first"


@dataclass(frozen=True)
class NegotiationResult:
    decision: Decision
    semantic_score: float
    coerced: bool
    conditions: tuple[str, ...]
    reasons: tuple[str, ...]
    dimensions: dict[str, float]
    frame: SemanticFrame
    message: ProtocolMessage

    def to_dict(self) -> dict[str, object]:
        return {
            "decision": self.decision.value,
            "semantic_score": round(self.semantic_score, 4),
            "coerced": self.coerced,
            "conditions": list(self.conditions),
            "reasons": list(self.reasons),
            "dimensions": {
                key: round(value, 4) for key, value in self.dimensions.items()
            },
            "semantic_frame": self.frame.to_dict(),
            "protocol_message": self.message.to_dict(),
            "integrity_valid": self.message.verify(),
        }


class SemanticDiplomacyEngine:
    """Deterministic and auditable v0.1 negotiation policy."""

    def __init__(
        self, translator: BinharicSemanticTranslator | None = None
    ) -> None:
        self.translator = translator or BinharicSemanticTranslator()

    def evaluate(
        self, target: EntityState, request: StateChangeRequest
    ) -> NegotiationResult:
        translation = self.translator.translate(target, request)
        frame = translation.frame
        dimensions = frame.dimensions
        semantic_score = frame.semantic_score
        coerced = request.actor_power >= 0.85 and semantic_score < 0.55
        conditions: list[str] = []
        reasons: list[str] = []

        if target.agency == AgencyLevel.REACTIVE:
            decision = Decision.CONFLICT_FIRST
            reasons.append("target lacks the agency required for semantic negotiation")
        elif frame.ontology_compatibility < 0.5:
            decision = Decision.REJECT
            reasons.append("the request and target do not share a sufficient ontology")
        elif (
            target.agency == AgencyLevel.RITUALIZED
            and frame.ritual_compatibility < 0.5
        ):
            decision = Decision.REQUIRE_RITUAL
            conditions.append("supply a recognized ritual or operational sequence")
        elif target.memory_continuity < 0.35 and not request.restoration_offered:
            decision = Decision.REQUIRE_RESTORATION
            conditions.append("restore or reconstruct the target's memory chain")
        elif frame.identity_recognition < 0.2 and frame.relationship < 0.25:
            decision = Decision.REJECT
            reasons.append("strong negative relationship history and insufficient recognition")
        elif frame.identity_recognition < 0.2 and frame.relationship < 0.55:
            decision = Decision.REQUIRE_RECOGNITION
            conditions.append("establish an identity or historical relationship claim")
        elif semantic_score >= 0.72:
            decision = Decision.ACCEPT
            reasons.append("identity, purpose, and context are sufficiently aligned")
        elif semantic_score >= 0.5:
            decision = Decision.ACCEPT_WITH_CONDITION
            conditions.append("preserve identity and provide a reversible transition")
        else:
            decision = Decision.REJECT
            reasons.append("semantic alignment is below the acceptance threshold")

        if coerced:
            reasons.append("actor power may force execution but does not constitute consent")

        return NegotiationResult(
            decision=decision,
            semantic_score=semantic_score,
            coerced=coerced,
            conditions=tuple(conditions),
            reasons=tuple(reasons),
            dimensions=dimensions,
            frame=frame,
            message=translation.message,
        )
