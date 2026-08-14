# Mechanicus Binharic Frontline

> **Machine Spirits, Forge Worlds, and Protocols for Ten-Thousand-Year Civilizations**

[Bilingual README](README.md) · [English documentation index](docs/documentation-index.md)

## Provenance

This repository was **scaffolded and implemented by OpenAI Codex** under human guidance. A human supplied the research direction, conceptual rules, and acceptance goals. The repository does not record that person's name, email address, account name, or other identifying information.

## Project Scope

Starting from the **Adeptus Mechanicus, Binharic, Machine Spirits, Titans, Forge Worlds, STCs, and the Dark Mechanicum** of Warhammer 40,000, this project asks how machines, organizations, and civilizations preserve identity, negotiate meaning, and resist schism or corruption across ten thousand years.

This project studies how a long-lived autonomous entity preserves identity continuity, establishes shared meaning, accepts or rejects external influence, and adapts, splits, merges, undergoes identity replacement, or collapses under pressure.

Warhammer 40,000 is used only as an extreme stress-test environment: millennial time scales, severe information loss, fragmented civilizations, fused technical and religious systems, and competing ontologies. The goal is a testable **Long-lived Autonomous System Evolution Framework**, not a reproduction of the 40K setting.

The project has two components:

- **Legacy Polity Model (LPM):** represents the state, continuity, and evolution of long-lived entities.
- **Binharic Semantic Protocol (BSP):** encodes an actor's intent as a state-change request that a target entity can evaluate. It is a semantic negotiation protocol, not a word-for-word natural-language translator.

Keywords: `Warhammer 40K`, `Adeptus Mechanicus`, `Mechanicus`, `Binharic`, `Machine Spirit`, `Titan`, `Forge World`, `Dark Mechanicum`, `STC`.

New here? Start with
[Warhammer 40K, Adeptus Mechanicus, and Binharic: A Reader's Guide](docs/warhammer-40k-mechanicus-binharic-guide.md),
which connects Tech-Priests, the Omnissiah, the Noosphere, Machine Spirits,
and Binharic to the research model.

## Active Model: v0.1

### Entity State

```text
E(t) = (Or, T, M, I, Pu, Pw, S, A, On, R, B)

Or  Origin
T   Tradition
M   Memory continuity
I   Identity coherence
Pu  Purpose alignment
Pw  Power / execution capacity
S   Security
A   Agency
On  Ontology
R   Relationship network
B   Belief reinforcement
```

State transition:

```text
E(t+1) = F(E(t), external_event, internal_pressure, relationship_change)
```

Active continuity score:

```text
continuity =
  0.30 × identity_coherence
+ 0.25 × memory_continuity
+ 0.20 × purpose_alignment
+ 0.15 × relationship_support
+ 0.10 × security
```

Relationship values are mapped from `[-1, 1]` to `[0, 1]` and averaged. The weights and thresholds are testable v0.1 hypotheses, not historical measurements.

### Agency Levels

| Level | Name | Interpretation |
|---:|---|---|
| 0 | Reactive | Stimulus-response only; uses `CONFLICT_FIRST` |
| 1 | Ritualized | Requires a recognized ritual or fixed sequence |
| 2 | Adaptive | Adjusts behavior using history and state |
| 3 | Political | Negotiates identity, relationships, and conditions |
| 4 | Civilizational | Maintains institutions and multi-entity networks |

### Transition Types

- `MAINTAIN`
- `ADAPT`
- `DIVERGENT_SUCCESSOR`
- `SCHISM`
- `MERGE` (defined; multi-entity merge logic is not implemented yet)
- `IDENTITY_REPLACEMENT`
- `COLLAPSE`
- `ONTOLOGY_SHIFT`

The active rules are documented in [State Machine](model/state-machine.md) and [Transition Rules](model/transition-rules.md).

## Active Translator

`BinharicSemanticTranslator` converts a `StateChangeRequest` into:

```text
SemanticFrame + signed ProtocolMessage
```

Pipeline:

```text
Agency classification
→ Identity recognition
→ Legacy/state mapping
→ Security interpretation
→ Power evaluation
→ Ontology and ritual compatibility
→ BSP encoding
```

The translator does not accept or reject a request. `SemanticDiplomacyEngine` consumes the translation and returns one of:

```text
ACCEPT
ACCEPT_WITH_CONDITION
REJECT
REQUIRE_RECOGNITION
REQUIRE_RITUAL
REQUIRE_RESTORATION
CONFLICT_FIRST
```

Active semantic score:

```text
semantic_score =
  0.24 × identity_recognition
+ 0.20 × relationship
+ 0.20 × purpose_alignment
+ 0.14 × security_impact
+ 0.14 × ontology_compatibility
+ 0.08 × ritual_compatibility
```

`actor_power` is recorded and used for coercion detection, but it is not part of the semantic score. Power does not count as consent. Ontology mismatch, insufficient agency, or a missing required ritual can override the aggregate score.

The signed BSP message carries identity, relationship, state-change, context, compatibility, trust, and SHA-256 integrity data. Its `object` must match the target entity ID or translation fails with `TranslationError`.

## Using the Translator

Python 3.9+ is required. The core implementation uses only the standard library.

### 0. Start with the demos

- **Static demo:** open [`demo/index.html`](demo/index.html) directly in a browser; no install or server is required.
- **Runnable demo:** run `python3 demo/run_demo.py` from the repository root to execute both real showcase scenarios with a readable summary.

See [`demo/README.md`](demo/README.md) for the short demo guide.

```python
from legacy_polity_model import (
    AgencyLevel,
    BinharicSemanticTranslator,
    EntityState,
    SemanticDiplomacyEngine,
    StateChangeRequest,
)

target = EntityState(
    entity_id="titan-aurora",
    name="Aurora Invicta",
    origin="Legio Aurora",
    traditions=("awakening litany",),
    memories=("oath of the eastern gate",),
    identity_claims=("guardian of helios",),
    purposes=("defense",),
    ontology="mechanicus-sacral",
    relationships={"techmarine-vale": 0.7},
    memory_continuity=0.82,
    identity_coherence=0.88,
    purpose_alignment=0.90,
    power=0.72,
    security=0.55,
    belief_strength=0.74,
    agency=AgencyLevel.POLITICAL,
)

request = StateChangeRequest(
    actor_id="techmarine-vale",
    actor_origin="Mars-trained, chapter-affiliated",
    identity_claims=("guardian of helios", "bearer of ancient oath"),
    relationship_claim="recognized keeper",
    object="titan-aurora",
    current_state="dormant",
    target_state="combat-ready",
    intent="restore ordained function",
    purpose="defense",
    memory_claims=("oath of the eastern gate",),
    tradition_claims=("awakening litany",),
    security_effect=0.8,
    actor_power=0.65,
    ontology="mechanicus-sacral",
    ritual_offered=True,
    restoration_offered=True,
)

translation = BinharicSemanticTranslator().translate(target, request)
assert translation.message.verify()
print(translation.frame.to_dict())

decision = SemanticDiplomacyEngine().evaluate(target, request)
print(decision.decision.value)
```

Run from the source tree:

```bash
PYTHONPATH=src python your_script.py
```

Run JSON scenarios:

```bash
PYTHONPATH=src python -m legacy_polity_model.cli examples/titan-awakening.json
PYTHONPATH=src python -m legacy_polity_model.cli examples/lost-forge-world.json
```

Run tests:

```bash
PYTHONPATH=src python -m unittest discover -s tests -p 'test_*.py'
```

## Documentation

- [Complete English documentation index](docs/documentation-index.md)
- [Model evolution](docs/model-evolution.md)
- [Warhammer 40,000 validation](docs/warhammer-stress-tests.md)
- [Research roadmap](docs/research-roadmap.md)
- [Entity model](model/entity-model.md)
- [State machine](model/state-machine.md)
- [Transition rules](model/transition-rules.md)
- [Semantic diplomacy engine](translator/semantic-diplomacy-engine.md)
- [Binharic Semantic Protocol](translator/binharic-semantic-protocol.md)

## Repository Map

```text
docs/          Model history, stress tests, roadmap, and documentation index
model/         Entity, state-machine, and transition specifications
translator/    Semantic-engine and BSP specifications
src/           Python reference implementation
tests/         Case specifications and automated tests
examples/      Executable JSON scenarios
simulations/   Identity drift, belief feedback, and replacement experiments
demo/          Dependency-free static preview and one-command live showcase
```

## Research Boundaries

- The scorer uses exact concept-set overlap, not embeddings or a large language model.
- Warp feedback and collective resonance must be explicit ontology modifiers.
- `CONFLICT_FIRST` means semantic negotiation is unavailable; it does not authorize violence.
- 40K names and setting details are unofficial research cases; all associated rights belong to their respective owners.

## Current Version

`0.1.0`: deterministic state model, independent semantic translator, BSP integrity verification, negotiation engine, executable scenarios, and automated tests.
