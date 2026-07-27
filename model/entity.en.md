# Entity Model

[Bilingual / Chinese version](entity.md)

## State

An entity contains a stable identifier, narrative fields, normalized continuous variables, and a relationship network.

Narrative fields:

- `origin`: the asserted origin.
- `traditions`: repeated practices and institutional patterns.
- `memories`: retained and retrievable historical fragments.
- `identity_claims`: statements the entity makes about what it is.
- `purposes`: recognized goals.
- `ontology`: what the entity accepts as existing, causal, and evidential.

Continuous variables use the range `[0, 1]`:

- `memory_continuity`
- `identity_coherence`
- `purpose_alignment`
- `power`
- `security`
- `belief_strength`

The relationship network maps another entity ID to a value in `[-1, 1]`. Negative values indicate hostility; positive values indicate trust or recognition.

## Agency

| Level | Name | Behavioral capacity |
|---:|---|---|
| 0 | Reactive | Stimulus-response behavior without identity negotiation |
| 1 | Ritualized | Accepts fixed rituals or protocols |
| 2 | Adaptive | Adjusts behavior using history |
| 3 | Political | Negotiates identity, relationships, and conditions |
| 4 | Civilizational | Maintains institutions and multi-actor networks |

## Invariants

- Numeric values must remain in range.
- The entity ID remains stable during a state transition; splits and mergers must create new IDs and lineage records.
- Ontology changes must be explicit and cannot be hidden inside an ordinary pressure term.
- Identity continuity is multidimensional and cannot be determined by a single field.
