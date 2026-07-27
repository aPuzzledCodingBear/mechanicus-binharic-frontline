from __future__ import annotations

from dataclasses import dataclass, field, replace
from enum import Enum, IntEnum
from typing import Any


class AgencyLevel(IntEnum):
    REACTIVE = 0
    RITUALIZED = 1
    ADAPTIVE = 2
    POLITICAL = 3
    CIVILIZATIONAL = 4


class LifecycleState(str, Enum):
    DORMANT = "dormant"
    ACTIVE = "active"
    STRESSED = "stressed"
    ADAPTING = "adapting"
    SCHISM = "schism"
    REPLACED = "replaced"
    COLLAPSED = "collapsed"


def _bounded(name: str, value: float, lower: float, upper: float) -> None:
    if not lower <= value <= upper:
        raise ValueError(f"{name} must be between {lower} and {upper}; got {value}")


@dataclass(frozen=True)
class EntityState:
    entity_id: str
    name: str
    origin: str
    traditions: tuple[str, ...] = ()
    memories: tuple[str, ...] = ()
    identity_claims: tuple[str, ...] = ()
    purposes: tuple[str, ...] = ()
    ontology: str = "material-causal"
    relationships: dict[str, float] = field(default_factory=dict)
    memory_continuity: float = 1.0
    identity_coherence: float = 1.0
    purpose_alignment: float = 1.0
    power: float = 0.5
    security: float = 0.5
    belief_strength: float = 0.5
    agency: AgencyLevel = AgencyLevel.ADAPTIVE
    lifecycle: LifecycleState = LifecycleState.ACTIVE
    lineage: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not self.entity_id.strip():
            raise ValueError("entity_id cannot be empty")
        if not self.name.strip():
            raise ValueError("name cannot be empty")
        for name in (
            "memory_continuity",
            "identity_coherence",
            "purpose_alignment",
            "power",
            "security",
            "belief_strength",
        ):
            _bounded(name, float(getattr(self, name)), 0.0, 1.0)
        for other_id, value in self.relationships.items():
            if not other_id.strip():
                raise ValueError("relationship IDs cannot be empty")
            _bounded(f"relationship[{other_id}]", float(value), -1.0, 1.0)

    def with_updates(self, **changes: Any) -> EntityState:
        """Return a validated copy while preserving immutable-state semantics."""
        return replace(self, **changes)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> EntityState:
        values = dict(data)
        values["agency"] = AgencyLevel(values.get("agency", AgencyLevel.ADAPTIVE))
        values["lifecycle"] = LifecycleState(
            values.get("lifecycle", LifecycleState.ACTIVE)
        )
        for key in (
            "traditions",
            "memories",
            "identity_claims",
            "purposes",
            "lineage",
        ):
            values[key] = tuple(values.get(key, ()))
        return cls(**values)

    def to_dict(self) -> dict[str, Any]:
        return {
            "entity_id": self.entity_id,
            "name": self.name,
            "origin": self.origin,
            "traditions": list(self.traditions),
            "memories": list(self.memories),
            "identity_claims": list(self.identity_claims),
            "purposes": list(self.purposes),
            "ontology": self.ontology,
            "relationships": dict(sorted(self.relationships.items())),
            "memory_continuity": self.memory_continuity,
            "identity_coherence": self.identity_coherence,
            "purpose_alignment": self.purpose_alignment,
            "power": self.power,
            "security": self.security,
            "belief_strength": self.belief_strength,
            "agency": int(self.agency),
            "lifecycle": self.lifecycle.value,
            "lineage": list(self.lineage),
        }
