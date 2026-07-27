# Entity Model

[English](entity.en.md)

## 状态

实体由稳定标识、叙事字段、归一化连续变量和关系网络构成。

叙事字段：

- `origin`：起源声明。
- `traditions`：重复实践与制度化模式。
- `memories`：被保留和可调用的历史片段。
- `identity_claims`：实体关于“我是谁”的声明。
- `purposes`：被承认的目标。
- `ontology`：实体接受什么存在、因果与证据。

连续变量范围均为 `[0, 1]`：

- `memory_continuity`
- `identity_coherence`
- `purpose_alignment`
- `power`
- `security`
- `belief_strength`

关系网络将对方实体 ID 映射到 `[-1, 1]` 的关系值。负数表示敌对，正数表示信任或承认。

## 能动性

| Level | 名称 | 行为能力 |
|---:|---|---|
| 0 | Reactive | 刺激—响应，无身份协商 |
| 1 | Ritualized | 接受固定仪式或协议 |
| 2 | Adaptive | 能根据历史调整行为 |
| 3 | Political | 能协商身份、关系与条件 |
| 4 | Civilizational | 能维护制度和多主体关系网络 |

## 不变量

- 数值不得越界。
- Entity ID 在状态迁移中保持稳定；分裂或融合必须创建新 ID 和谱系记录。
- 本体论变化必须显式记录，不能隐藏在普通压力项中。
- 身份连续性是多维判断，不由任何单项数值独占。
