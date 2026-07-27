# Identity Drift Simulation

[English](README.en.md)

计划扫描 `memory_loss`、`identity_pressure` 与关系支持，观察实体从 `MAINTAIN` 经过 `ADAPT` 到 `SCHISM`、`IDENTITY_REPLACEMENT` 或 `COLLAPSE` 的边界。

最低实验要求：

1. 固定随机种子或使用确定性网格。
2. 记录所有输入参数与模型版本。
3. 输出阈值附近的反例，而不只展示符合预期的结果。
