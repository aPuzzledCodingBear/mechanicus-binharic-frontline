# Demo / 演示

这里把项目原有的模型、CLI 和 JSON 场景整理成两个明确入口。

## 静态 demo

直接用浏览器打开 [`index.html`](index.html)。它不加载外部资源，也不需要构建或服务器；页面展示 `titan-awakening.json` 的一次已验证结果快照。

## Runnable demo

从仓库根目录运行：

```bash
python3 demo/run_demo.py
```

脚本会运行两个 showcase 场景并打印适合阅读的摘要。也可以指定任意一个或多个场景：

```bash
python3 demo/run_demo.py examples/titan-awakening.json
```

它直接调用 `src/legacy_polity_model` 中的真实实现，不维护另一套 demo 逻辑。
