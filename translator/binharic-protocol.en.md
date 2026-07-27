# Binharic Semantic Protocol

[Bilingual / Chinese version](binharic-protocol.md)

BSP is a normalized inter-entity state-change envelope, not a literal implementation of a fictional language.

## Message Structure

```text
HEADER
  protocol_version
  message_id
  origin
  identity
  relationship_claim

PAYLOAD
  object
  current_state
  target_state
  intent

CONTEXT
  memory_claims
  tradition_claims
  purpose
  security_effect
  ontology

VERIFY
  compatibility
  trust
  integrity
```

## Normalization

- JSON keys are sorted lexicographically.
- Text is encoded as UTF-8.
- `integrity` is a SHA-256 digest of every field except itself.
- Numeric ranges are validated during construction.
- Unknown fields must not silently alter decision semantics.

## A Valid Protocol Message Is Not Authorization

A complete and valid message proves only that a request was encoded consistently. It does not prove target consent or legitimate requester power.
