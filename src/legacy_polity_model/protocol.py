from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from typing import Any
from uuid import uuid4


@dataclass(frozen=True)
class ProtocolMessage:
    protocol_version: str
    message_id: str
    origin: str
    identity: tuple[str, ...]
    relationship_claim: str
    object: str
    current_state: str
    target_state: str
    intent: str
    memory_claims: tuple[str, ...]
    tradition_claims: tuple[str, ...]
    purpose: str
    security_effect: float
    ontology: str
    compatibility: float
    trust: float
    integrity: str = ""

    def __post_init__(self) -> None:
        for name in ("compatibility", "trust"):
            value = getattr(self, name)
            if not 0.0 <= value <= 1.0:
                raise ValueError(f"{name} must be between 0 and 1")
        if not -1.0 <= self.security_effect <= 1.0:
            raise ValueError("security_effect must be between -1 and 1")

    def unsigned_dict(self) -> dict[str, Any]:
        value = asdict(self)
        value.pop("integrity")
        return value

    def expected_integrity(self) -> str:
        payload = json.dumps(
            self.unsigned_dict(),
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
        ).encode("utf-8")
        return hashlib.sha256(payload).hexdigest()

    def signed(self) -> ProtocolMessage:
        return replace(self, integrity=self.expected_integrity())

    def verify(self) -> bool:
        return bool(self.integrity) and self.integrity == self.expected_integrity()

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(
        cls, values: dict[str, Any], verify_integrity: bool = True
    ) -> ProtocolMessage:
        payload = dict(values)
        for key in ("identity", "memory_claims", "tradition_claims"):
            payload[key] = tuple(payload.get(key, ()))
        message = cls(**payload)
        if verify_integrity and not message.verify():
            raise ValueError("protocol message integrity verification failed")
        return message

    @classmethod
    def create(cls, **values: Any) -> ProtocolMessage:
        values.setdefault("protocol_version", "BSP/0.1")
        values.setdefault("message_id", str(uuid4()))
        for key in ("identity", "memory_claims", "tradition_claims"):
            values[key] = tuple(values.get(key, ()))
        return cls(**values).signed()
