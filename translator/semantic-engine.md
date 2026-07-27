# Semantic Diplomacy Engine

[English](semantic-engine.en.md)

## 目标

输入是行动者的状态变化意图，输出是目标实体对该请求的可解释决策。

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

参考实现将流程拆成两个明确阶段：

1. `BinharicSemanticTranslator.translate(target, request)` 生成
   `SemanticFrame + ProtocolMessage`。
2. `SemanticDiplomacyEngine.evaluate(target, request)` 使用语义帧作出决策。

翻译阶段不作出接受决定，决策阶段也不重新解释原始字段。这样可以独立测试编码规则与协商规则。

## Semantic Frame

语义帧必须显式提供：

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

如果请求中的 `object` 与目标实体 ID 不一致，翻译器必须失败，不允许把请求静默发送给错误实体。

## 决策

- `ACCEPT`
- `ACCEPT_WITH_CONDITION`
- `REJECT`
- `REQUIRE_RECOGNITION`
- `REQUIRE_RITUAL`
- `REQUIRE_RESTORATION`
- `CONFLICT_FIRST`

## 评分维度

- Identity recognition：请求者提供的身份声明是否与目标记忆相容。
- Relationship：目标是否承认请求者。
- Purpose alignment：请求是否符合目标目的。
- Security impact：请求提高还是削弱安全。
- Ontology compatibility：双方是否共享足够的因果和存在论假设。
- Power：请求者是否有执行能力；此项不能代替同意。

引擎返回逐项分数和理由，避免不可审计的总分。
