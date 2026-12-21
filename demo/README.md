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

## Archive negotiation / 档案协商

Run from the repository root / 在仓库根目录运行：

```sh
python3 demo/archive_negotiation.py
PYTHONPATH=src python3 -m unittest discover -s tests -p 'test_*.py'
```

The archives of Cinder and Lantern receive an identical request to review a
sealed index. For each direction, request text, claims, purpose, ontology and
power are held constant. A fulfilled pledge raises recipient-side trust; two
breaches lower it again using existing model events. The same histories give the
same results with the actors swapped; if their histories differ, opposite
directions can give opposite decisions.

两座虚构档案库收到同一份查阅封存目录的请求，每个方向内固定文本、声明、目的、
本体论与权力，只用现有事件改变接收方记下的信任：履约增加信任，两次失信令信任跌至
负值。互换角色并重放同样的历史，结果不变；若两方各自记录的历史不同，双向决策也可以不同。

| History / 历史 | Recorded trust / 信任 | Score / 语义分 | Outcome / 结果 |
| --- | ---: | ---: | --- |
| Known ally / 已知盟友 | +0.90 | 0.736 | Accept / 接受 |
| Stranger / 陌生方 | 0.00 (no entry) | 0.646 | Require recognition / 请求身份或历史证据 |
| Former ally after breaches / 失信的昔日盟友 | −0.90 | 0.556 | Reject / 拒绝 |
| Stranger adds matching memory claim / 陌生方补充匹配的共同记忆声明 | 0.00 (no entry) | 0.886 | Accept / 接受 |

The added v0.1 policy distinguishes absent history from strongly negative
history: when recognition is below 0.20 and raw trust below −0.50 (normalized
relationship below 0.25), refuse rather than ask for evidence. The older agency,
ontology, ritual and restoration gates still take priority. These are toy
thresholds; the state stores an aggregate relationship, not an event log.
Matching claim text models recognition, not authenticated evidence. A matching
memory is not proof of who sent it. BSP integrity is an unkeyed checksum, not
authentication; no actual archive, access rights or state change is executed.

新增 v0.1 规则区分「没有历史」与「关系显著恶化」：身份认可低于 0.20 且原始信任低于
−0.50（归一化关系低于 0.25）时直接拒绝，而不是要求补证。能动性、本体论、仪式及恢复的
原有门槛仍优先。阈值只是演示假设，状态只保留关系分，不存事件履历。文本匹配只模拟
认可，不能认证证据或发送方；BSP 完整性是无密钥校验，不是身份认证。本演示不会开启任何
实际档案、授予权限或执行请求。
