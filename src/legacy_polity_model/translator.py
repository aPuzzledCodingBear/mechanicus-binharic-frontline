from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .entity import EntityState
from .protocol import ProtocolMessage
from .transitions import clamp


class TranslationError(ValueError):
    """Raised when an intent cannot be represented as a valid target request."""


@dataclass(frozen=True)
class StateChangeRequest:
    actor_id: str
    actor_origin: str
    identity_claims: tuple[str, ...]
    relationship_claim: str
    object: str
    current_state: str
    target_state: str
    intent: str
    purpose: str
    memory_claims: tuple[str, ...] = ()
    tradition_claims: tuple[str, ...] = ()
    security_effect: float = 0.0
    actor_power: float = 0.5
    ontology: str = "material-causal"
    ritual_offered: bool = False
    restoration_offered: bool = False

    def __post_init__(self) -> None:
        for name in (
            "actor_id",
            "actor_origin",
            "object",
            "current_state",
            "target_state",
            "intent",
            "purpose",
        ):
            if not getattr(self, name).strip():
                raise ValueError(f"{name} cannot be empty")
        if not -1.0 <= self.security_effect <= 1.0:
            raise ValueError("security_effect must be between -1 and 1")
        if not 0.0 <= self.actor_power <= 1.0:
            raise ValueError("actor_power must be between 0 and 1")


@dataclass(frozen=True)
class SemanticFrame:
    target_id: str
    agency_level: int
    identity_recognition: float
    relationship: float
    object: str
    current_state: str
    target_state: str
    purpose: str
    purpose_alignment: float
    security_interpretation: str
    security_impact: float
    power_evaluation: str
    actor_power: float
    ontology_compatibility: float
    ritual_compatibility: float
    semantic_score: float

    @property
    def dimensions(self) -> dict[str, float]:
        return {
            "identity_recognition": self.identity_recognition,
            "relationship": self.relationship,
            "purpose_alignment": self.purpose_alignment,
            "security_impact": self.security_impact,
            "ontology_compatibility": self.ontology_compatibility,
            "ritual_compatibility": self.ritual_compatibility,
            "actor_power": self.actor_power,
        }

    def to_dict(self) -> dict[str, Any]:
        return {
            "agency_classification": self.agency_level,
            "identity_recognition": self.identity_recognition,
            "legacy_mapping": {
                "target_id": self.target_id,
                "object": self.object,
                "current_state": self.current_state,
                "target_state": self.target_state,
                "purpose": self.purpose,
            },
            "purpose_alignment": self.purpose_alignment,
            "relationship": self.relationship,
            "security_interpretation": self.security_interpretation,
            "security_impact": self.security_impact,
            "power_evaluation": self.power_evaluation,
            "actor_power": self.actor_power,
            "ontology_compatibility": self.ontology_compatibility,
            "ritual_compatibility": self.ritual_compatibility,
            "semantic_score": self.semantic_score,
        }


@dataclass(frozen=True)
class TranslationResult:
    frame: SemanticFrame
    message: ProtocolMessage

    def to_dict(self) -> dict[str, Any]:
        return {
            "semantic_frame": self.frame.to_dict(),
            "protocol_message": self.message.to_dict(),
            "integrity_valid": self.message.verify(),
        }


def semantic_overlap(left: tuple[str, ...], right: tuple[str, ...]) -> float:
    """Return normalized exact-concept overlap for the v0.1 semantic graph."""
    if not left or not right:
        return 0.0
    left_set = {item.strip().casefold() for item in left if item.strip()}
    right_set = {item.strip().casefold() for item in right if item.strip()}
    if not left_set or not right_set:
        return 0.0
    return len(left_set & right_set) / len(left_set | right_set)


class BinharicSemanticTranslator:
    """Translate an intent into an auditable semantic frame and BSP message."""

    def translate(
        self, target: EntityState, request: StateChangeRequest
    ) -> TranslationResult:
        if request.object != target.entity_id:
            raise TranslationError(
                f"request object {request.object!r} does not match target "
                f"{target.entity_id!r}"
            )

        relationship = (target.relationships.get(request.actor_id, 0.0) + 1.0) / 2.0
        identity = max(
            semantic_overlap(request.identity_claims, target.identity_claims),
            semantic_overlap(request.memory_claims, target.memories),
        )
        target_purposes = {value.casefold() for value in target.purposes}
        purpose = 1.0 if request.purpose.casefold() in target_purposes else 0.25
        security = clamp((request.security_effect + 1.0) / 2.0)
        ontology = 1.0 if request.ontology == target.ontology else 0.15
        ritual = (
            1.0
            if request.ritual_offered
            else semantic_overlap(request.tradition_claims, target.traditions)
        )
        score = (
            0.24 * identity
            + 0.20 * relationship
            + 0.20 * purpose
            + 0.14 * security
            + 0.14 * ontology
            + 0.08 * ritual
        )
        frame = SemanticFrame(
            target_id=target.entity_id,
            agency_level=int(target.agency),
            identity_recognition=identity,
            relationship=relationship,
            object=request.object,
            current_state=request.current_state,
            target_state=request.target_state,
            purpose=request.purpose,
            purpose_alignment=purpose,
            security_interpretation=self._interpret_security(request.security_effect),
            security_impact=security,
            power_evaluation=self._evaluate_power(target, request.actor_power),
            actor_power=request.actor_power,
            ontology_compatibility=ontology,
            ritual_compatibility=ritual,
            semantic_score=score,
        )
        message = ProtocolMessage.create(
            origin=request.actor_origin,
            identity=request.identity_claims,
            relationship_claim=request.relationship_claim,
            object=request.object,
            current_state=request.current_state,
            target_state=request.target_state,
            intent=request.intent,
            memory_claims=request.memory_claims,
            tradition_claims=request.tradition_claims,
            purpose=request.purpose,
            security_effect=request.security_effect,
            ontology=request.ontology,
            compatibility=score,
            trust=relationship,
        )
        return TranslationResult(frame=frame, message=message)

    @staticmethod
    def _interpret_security(effect: float) -> str:
        if effect > 0.2:
            return "reinforces_security"
        if effect < -0.2:
            return "threatens_security"
        return "security_neutral"

    @staticmethod
    def _evaluate_power(target: EntityState, actor_power: float) -> str:
        if actor_power >= 0.85 and actor_power > target.power:
            return "coercive_superiority"
        if actor_power >= target.power:
            return "sufficient_capacity"
        return "limited_capacity"
