# Warhammer 40,000 压力测试

[English](warhammer-validation.en.md)

这些案例是概念压力测试，不声称提供完整的设定学考据。

| 场景 | 模型问题 | 预期转化 | 关键变量 |
|---|---|---|---|
| Titan awakening | 唤醒是权限检查还是身份连续性恢复？ | maintain/adapt | identity, memory, relationship, ritual |
| Lost Forge World | 长期隔离是否必然意味着背叛？ | divergent successor | origin, ontology, relationship |
| Dark Mechanicum | “腐化”能否被更精确描述？ | schism/identity replacement | ontology, power, belief |
| Chaos machine | 外部影响何时改写现实反馈？ | ontology shift | warp modifier, security, identity |
| Ork technology | 非文本知识如何保持连续？ | maintain/adapt | species memory, collective resonance |
| Necron polity | 低宗教依赖是否等于无身份动力？ | maintain/schism | memory, hierarchy, purpose |

## 判定标准

一个案例“通过”至少需要满足：

1. 模型能区分身份连续性与表面服从。
2. 结果不是预先写死的忠诚/腐化二元分类。
3. 相同请求在不同本体论与关系条件下可产生不同决策。
4. 关键假设能在输入和结果中被追踪。

详细案例分别位于 `tests/*.md`。

## 尚未解决

- Warp 反馈需要独立的本体论修正器，不能仅作为高强度外部压力。
- Tyranid 等实体需要 conflict-first 路径。
- 群体场、种族记忆和分布式认知需要比单实体向量更丰富的网络模型。
