# Transition Rules

[English](transition-rules.en.md)

## 输入事件

事件包含：

- `kind`
- `intensity`
- `memory_loss`
- `identity_pressure`
- `security_shock`
- `power_delta`
- `relationship_delta`
- `belief_delta`
- 可选的 `ontology_override`

## 更新顺序

1. 应用直接损失与增益。
2. 更新关系网络。
3. 应用安全—信念反馈。
4. 若存在本体论覆盖，单独标记 `ONTOLOGY_SHIFT`。
5. 重新计算连续性与转化分类。

## 默认阈值

| 条件 | 默认分类 |
|---|---|
| continuity ≥ 0.72 且冲击较小 | MAINTAIN |
| continuity ≥ 0.52 | ADAPT |
| 内部连续性高、外部关系支持低 | DIVERGENT_SUCCESSOR |
| identity < 0.35 且 belief 替代增强 | IDENTITY_REPLACEMENT |
| identity < 0.42 且关系极化 | SCHISM |
| continuity < 0.25 且 power < 0.25 | COLLAPSE |

阈值按优先级判断，因此本体论变化、身份替换与崩解不会被更宽泛的 `ADAPT` 吞掉。

## 反强制混淆

高权力请求可以造成状态改变，但不能自动提高语义接受度。实现把 `accepted` 与 `coerced` 分开记录。
