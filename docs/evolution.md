# 模型演化历史

[English](evolution.en.md)

## Iteration 0：机械翻译器

初始假设是线性的语言转换：

```text
Natural language → High Gothic → Binharic → Machine action
```

它不能解释大型机器的稳定性格、不同 Forge World 的仪式差异、非病毒式的身份腐化，也不能解释失联文明为什么仍可能合理运行。

## Iteration 1：Machine Identity

Machine Spirit 被重新描述为长期运行系统产生的身份连续性：

```text
memory + operational pattern + tradition + adaptive behavior
```

这能解释古老机器的偏好与拒绝行为，但分析单位仍被错误地限制在“机器”。

## Iteration 2：Legacy Entity

分析单位改为历史实体。实体由起源、模式、身份、目的、记忆与适应共同构成。STC、Forge World、失落殖民地和分裂派系因此可以进入同一分析框架。

## Iteration 3：Polity 与关系网络

大型机器和技术共同体更接近城邦、贵族家族或国家遗产，而不是孤立设备。身份被修正为：

```text
identity = origin + memory + tradition + relationship
```

关系不是附属元数据，而是身份的构成部分。

## Iteration 4：跨实体共同语义

Binharic 从“机器语言”改写为 **Inter-Polity Protocol**。通信不再是逐词翻译，而是：

```text
identity presentation
→ relationship negotiation
→ intent alignment
→ action agreement
```

## Iteration 5：权力与能动性

理性协商并非默认条件。模型加入能动性谱系、资源控制、暴力、权限与强制，从而区分反应系统、仪式化系统、适应实体、政治实体与文明实体。

## Iteration 6：安全与信念

模型不只问“相信什么”，还问“为什么需要相信”。信念反馈回路为：

```text
threat perception
→ security need
→ belief formation
→ ritual
→ identity reinforcement
→ stronger belief
```

## v0.1 的形式化修正

早期向量同时用 `O` 表示 Origin 和 Ontology。v0.1 改用 `Or` 与 `On`，并把 Relationship 与 Belief 纳入一等状态变量。状态转化使用显式枚举，避免把所有偏离都压成“腐化”。
