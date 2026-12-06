# Debug Registry（排障索引）

查问题前先检索本表，确认是否有同质症状的既有结论。
同一个症状不应在仓库里出现两套排查结论。

---

| 症状关键词 | 根因摘要 | 排障记录 |
|-----------|---------|---------|
| `pytest` 无用例 / 远程规则漂移 / `.srs` 缺失 / Clash 正则被截断 / HTML 200 | 本地未同步；sing-box 退出码未检查；远程 URL 未锁定；按逗号全量切分；缺少内容与零产出校验 | [2026-12-06-remote-rules-integration](records/2026-12-06-remote-rules-integration.md) |
