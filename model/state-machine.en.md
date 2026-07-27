# State Machine

[Bilingual / Chinese version](state-machine.md)

## Lifecycle States

```text
DORMANT → ACTIVE → STRESSED → ADAPTING
                    │          │
                    ├→ SCHISM ─┤
                    ├→ REPLACED
                    └→ COLLAPSED
```

`DIVERGENT_SUCCESSOR` is a transition classification, not a failure state. It normally results from long-term relationship isolation combined with stable internal continuity and substantial semantic divergence.

## Transition Classifications

- `MAINTAIN`: continuity remains substantially intact.
- `ADAPT`: practices change while core identity remains.
- `DIVERGENT_SUCCESSOR`: lineage is retained while an independent successor identity forms.
- `SCHISM`: the identity network splits.
- `MERGE`: multiple entities form a new identity.
- `IDENTITY_REPLACEMENT`: another identity occupies the continuity structure.
- `COLLAPSE`: the capacity to act and maintain identity fails.
- `ONTOLOGY_SHIFT`: the accepted model of existence or causality changes explicitly.

## Continuity Score

The reference implementation calculates:

```text
continuity =
  0.30 × identity_coherence
+ 0.25 × memory_continuity
+ 0.20 × purpose_alignment
+ 0.15 × relationship_support
+ 0.10 × security
```

These weights are v0.1 hypotheses and must be calibrated through cases and sensitivity analysis.
