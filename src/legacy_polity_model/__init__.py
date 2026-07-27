"""Reference implementation of the Legacy Polity Model."""

from .entity import AgencyLevel, EntityState, LifecycleState
from .semantic import (
    Decision,
    NegotiationResult,
    SemanticDiplomacyEngine,
)
from .translator import (
    BinharicSemanticTranslator,
    SemanticFrame,
    StateChangeRequest,
    TranslationError,
    TranslationResult,
)
from .transitions import (
    ExternalEvent,
    TransitionKind,
    TransitionResult,
    apply_event,
    continuity_score,
)

__all__ = [
    "AgencyLevel",
    "BinharicSemanticTranslator",
    "Decision",
    "EntityState",
    "ExternalEvent",
    "LifecycleState",
    "NegotiationResult",
    "SemanticDiplomacyEngine",
    "SemanticFrame",
    "StateChangeRequest",
    "TranslationError",
    "TranslationResult",
    "TransitionKind",
    "TransitionResult",
    "apply_event",
    "continuity_score",
]

__version__ = "0.1.0"
