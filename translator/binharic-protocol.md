# Binharic Semantic Protocol

[English](binharic-protocol.en.md)

BSP 是规范化的跨实体状态变化信封，不是某种虚构语言的逐字实现。

## 消息结构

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

## 规范化

- JSON 键按字典序排列。
- UTF-8 编码。
- `integrity` 是除自身以外所有字段的 SHA-256。
- 数值范围在构造时校验。
- 未知字段不得悄悄改变决策语义。

## 协议不是授权

完整且有效的消息只证明请求被一致编码；它不证明目标同意，也不证明请求者拥有合法权力。
