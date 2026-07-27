# State Machine

[English](state-machine.en.md)

## 生命周期状态

```text
DORMANT → ACTIVE → STRESSED → ADAPTING
                    │          │
                    ├→ SCHISM ─┤
                    ├→ REPLACED
                    └→ COLLAPSED
```

`DIVERGENT_SUCCESSOR` 是一种转化分类，不等同于失败状态。它通常由长期关系隔离、稳定内部连续性与显著语义分化共同产生。

## 转化分类

- `MAINTAIN`：连续性基本保持。
- `ADAPT`：改变实践但保留核心身份。
- `DIVERGENT_SUCCESSOR`：保留谱系，自成继承实体。
- `SCHISM`：身份网络分裂。
- `MERGE`：多个实体形成新身份。
- `IDENTITY_REPLACEMENT`：原身份连续性被另一身份占据。
- `COLLAPSE`：维持行动与身份的能力失效。
- `ONTOLOGY_SHIFT`：存在论或因果模型发生显式变化。

## 连续性分数

参考实现计算：

```text
continuity =
  0.30 × identity_coherence
+ 0.25 × memory_continuity
+ 0.20 × purpose_alignment
+ 0.15 × relationship_support
+ 0.10 × security
```

权重是 v0.1 假设，必须通过后续案例和敏感性分析校准。
