from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "demo"))
from archive_negotiation import fixtures

from legacy_polity_model import Decision, SemanticDiplomacyEngine


class ArchiveNegotiationTest(unittest.TestCase):
    def test_same_request_follows_history_in_both_directions(self):
        expected = (
            Decision.ACCEPT, Decision.REQUIRE_RECOGNITION, Decision.REJECT,
            Decision.ACCEPT,
        )
        for pair in (("cinder", "lantern"), ("lantern", "cinder")):
            with self.subTest(pair=pair):
                records = fixtures(*pair)
                self.assertIs(records[0][2], records[1][2])
                self.assertIs(records[0][2], records[2][2])
                self.assertNotIn(pair[0], records[1][1].relationships)
                self.assertAlmostEqual(records[0][1].relationships[pair[0]], 0.9)
                self.assertAlmostEqual(records[2][1].relationships[pair[0]], -0.9)
                engine = SemanticDiplomacyEngine()
                for (_, target, request), decision in zip(records, expected):
                    result = engine.evaluate(target, request)
                    self.assertEqual(result.decision, decision)
                    self.assertFalse(result.coerced)
                    self.assertTrue(result.message.verify())
                    if decision == Decision.REQUIRE_RECOGNITION:
                        self.assertTrue(result.conditions)

    def test_trust_is_not_reciprocal(self):
        # In the same counterfactual world, the two archives remember different histories.
        outbound = fixtures("cinder", "lantern")[0]
        inbound = fixtures("lantern", "cinder")[2]
        engine = SemanticDiplomacyEngine()
        self.assertEqual(engine.evaluate(*outbound[1:]).decision, Decision.ACCEPT)
        self.assertEqual(engine.evaluate(*inbound[1:]).decision, Decision.REJECT)
