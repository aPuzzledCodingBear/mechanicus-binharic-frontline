# Semantic Diplomacy Engine

[Bilingual / Chinese version](semantic-engine.md)

## Purpose

The input is an actor's state-change intent. The output is an explainable target decision.

```text
intent
→ agency classification
→ identity recognition
→ legacy mapping
→ security interpretation
→ power evaluation
→ negotiation
→ protocol encoding
```

The reference implementation separates two stages:

1. `BinharicSemanticTranslator.translate(target, request)` produces
   `SemanticFrame + ProtocolMessage`.
2. `SemanticDiplomacyEngine.evaluate(target, request)` makes a decision from the semantic frame.

Translation does not make an acceptance decision. Decision logic does not reinterpret the raw fields. This separation makes encoding and negotiation rules independently testable.

## Semantic Frame

The frame explicitly contains:

- `agency_classification`
- `identity_recognition`
- `legacy_mapping`
- `relationship`
- `purpose_alignment`
- `security_interpretation`
- `power_evaluation`
- `ontology_compatibility`
- `ritual_compatibility`
- `semantic_score`

If the request `object` does not match the target entity ID, translation fails rather than silently delivering the request to the wrong entity.

## Decisions

- `ACCEPT`
- `ACCEPT_WITH_CONDITION`
- `REJECT`
- `REQUIRE_RECOGNITION`
- `REQUIRE_RITUAL`
- `REQUIRE_RESTORATION`
- `CONFLICT_FIRST`

## Scoring Dimensions

- **Identity recognition:** whether requester identity and memory claims match the target's recognized history.
- **Relationship:** whether the target recognizes the requester.
- **Purpose alignment:** whether the request serves a target purpose.
- **Security impact:** whether the request raises or lowers target security.
- **Ontology compatibility:** whether both parties share enough causal and existential assumptions.
- **Ritual compatibility:** whether a required operating sequence is recognized.
- **Power:** whether the requester can execute the change; this field cannot substitute for consent.

The engine returns component scores and reasons rather than an unauditable total alone.
