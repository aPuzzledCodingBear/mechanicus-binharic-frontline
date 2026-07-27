import unittest

from legacy_polity_model.entity import AgencyLevel, EntityState
from legacy_polity_model.protocol import ProtocolMessage
from legacy_polity_model.semantic import (
    Decision,
    SemanticDiplomacyEngine,
    StateChangeRequest,
)
from legacy_polity_model.transitions import (
    ExternalEvent,
    TransitionKind,
    apply_event,
)


def make_entity(**overrides):
    values = {
        "entity_id": "entity-1",
        "name": "Test Entity",
        "origin": "founding charter",
        "traditions": ("awakening litany",),
        "memories": ("founding oath",),
        "identity_claims": ("guardian",),
        "purposes": ("defense",),
        "relationships": {"actor-1": 0.7},
        "memory_continuity": 0.85,
        "identity_coherence": 0.85,
        "purpose_alignment": 0.85,
        "power": 0.7,
        "security": 0.7,
        "belief_strength": 0.6,
        "agency": AgencyLevel.POLITICAL,
        "ontology": "shared",
    }
    values.update(overrides)
    return EntityState(**values)


def make_request(**overrides):
    values = {
        "actor_id": "actor-1",
        "actor_origin": "allied polity",
        "identity_claims": ("guardian",),
        "relationship_claim": "oath-bound ally",
        "object": "entity-1",
        "current_state": "dormant",
        "target_state": "active",
        "intent": "restore operation",
        "purpose": "defense",
        "memory_claims": ("founding oath",),
        "tradition_claims": ("awakening litany",),
        "security_effect": 0.7,
        "actor_power": 0.6,
        "ontology": "shared",
        "ritual_offered": True,
    }
    values.update(overrides)
    return StateChangeRequest(**values)


class EntityTests(unittest.TestCase):
    def test_rejects_out_of_range_state(self):
        with self.assertRaises(ValueError):
            make_entity(security=1.2)

    def test_round_trip_dict(self):
        entity = make_entity()
        self.assertEqual(EntityState.from_dict(entity.to_dict()), entity)


class TransitionTests(unittest.TestCase):
    def test_small_shock_maintains_continuity(self):
        result = apply_event(
            make_entity(),
            ExternalEvent(kind="minor interruption", intensity=0.2),
        )
        self.assertEqual(result.kind, TransitionKind.MAINTAIN)
        self.assertGreaterEqual(result.continuity_after, 0.72)

    def test_isolated_but_coherent_entity_is_divergent_successor(self):
        entity = make_entity(relationships={"actor-1": -0.7})
        result = apply_event(
            entity,
            ExternalEvent(
                kind="renewed doctrinal pressure",
                intensity=0.7,
                relationship_target="actor-1",
                relationship_delta=-0.2,
            ),
        )
        self.assertEqual(result.kind, TransitionKind.DIVERGENT_SUCCESSOR)

    def test_ontology_change_is_explicit(self):
        result = apply_event(
            make_entity(),
            ExternalEvent(
                kind="reality feedback",
                intensity=0.8,
                ontology_override="warp-feedback",
            ),
        )
        self.assertEqual(result.kind, TransitionKind.ONTOLOGY_SHIFT)

    def test_replacement_belief_can_replace_identity(self):
        result = apply_event(
            make_entity(identity_coherence=0.4, belief_strength=0.5),
            ExternalEvent(
                kind="replacement doctrine",
                intensity=0.9,
                identity_pressure=0.2,
                belief_delta=0.35,
            ),
        )
        self.assertEqual(result.kind, TransitionKind.IDENTITY_REPLACEMENT)


class SemanticEngineTests(unittest.TestCase):
    def test_aligned_request_is_accepted(self):
        result = SemanticDiplomacyEngine().evaluate(
            make_entity(), make_request()
        )
        self.assertEqual(result.decision, Decision.ACCEPT)
        self.assertTrue(result.message.verify())

    def test_ritualized_entity_requires_ritual(self):
        target = make_entity(agency=AgencyLevel.RITUALIZED)
        request = make_request(ritual_offered=False, tradition_claims=())
        result = SemanticDiplomacyEngine().evaluate(target, request)
        self.assertEqual(result.decision, Decision.REQUIRE_RITUAL)

    def test_reactive_entity_uses_conflict_first(self):
        target = make_entity(agency=AgencyLevel.REACTIVE)
        result = SemanticDiplomacyEngine().evaluate(target, make_request())
        self.assertEqual(result.decision, Decision.CONFLICT_FIRST)

    def test_ontology_mismatch_is_rejected_even_with_other_alignment(self):
        result = SemanticDiplomacyEngine().evaluate(
            make_entity(),
            make_request(ontology="incompatible"),
        )
        self.assertEqual(result.decision, Decision.REJECT)
        self.assertEqual(result.frame.ontology_compatibility, 0.15)

    def test_power_does_not_equal_consent(self):
        target = make_entity(
            relationships={"actor-1": -0.9},
            identity_claims=("other",),
            memories=("other history",),
        )
        request = make_request(
            identity_claims=("intruder",),
            memory_claims=("false claim",),
            purpose="extraction",
            security_effect=-0.8,
            actor_power=0.95,
        )
        result = SemanticDiplomacyEngine().evaluate(target, request)
        self.assertNotEqual(result.decision, Decision.ACCEPT)
        self.assertTrue(result.coerced)


class ProtocolTests(unittest.TestCase):
    def test_tampered_message_fails_integrity(self):
        message = ProtocolMessage.create(
            origin="origin",
            identity=("identity",),
            relationship_claim="ally",
            object="object",
            current_state="old",
            target_state="new",
            intent="change",
            memory_claims=(),
            tradition_claims=(),
            purpose="test",
            security_effect=0.0,
            ontology="shared",
            compatibility=0.8,
            trust=0.7,
        )
        self.assertTrue(message.verify())
        tampered = message.__class__(
            **{**message.to_dict(), "target_state": "tampered"}
        )
        self.assertFalse(tampered.verify())


if __name__ == "__main__":
    unittest.main()
