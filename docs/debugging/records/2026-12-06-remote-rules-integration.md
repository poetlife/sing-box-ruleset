# 远程规则接入与发布链路问题（2026-12-06）

## 症状

- 本地 `uv run pytest` 显示 `no tests ran`，但远端已有测试与 `remote_rules` 功能。
- 未安装 `sing-box` 时旧版 `convert.py` 返回 0，`output/` 中没有 `.srs`。
- 同一 `0.1.4` tag 重编得到的 Clash 规则条数与发布件不同（243 vs 251）。
- 含逗号的 `DOMAIN-REGEX` 在远程 Clash 规则解析时被截断。
- 远程规则为空或返回 HTML 时，编译可能继续并生成残缺规则集。

## 根因

- 本地 `origin/main` 引用未 fetch，工作区停留在 `0.1.3`。
- 旧版编译调用未检查 `sing-box` 退出码，也未校验产物。
- `remote_rules` 直接指向可移动分支，未锁定 commit 或内容哈希。
- Clash 解析使用无限制 `split(",")`，把正则中的逗号当成参数分隔符。
- 远程内容与解析结果没有空值/HTML/零产出校验。

## 修复

- 同步到 `0.1.4`，补齐测试与 `remote_rules`。
- `convert.py` 支持 `--require-sing-box`，校验 `.srs`、JSON 与 Clash 产物；失败返回非零退出码。
- `remote_rules` 固定上游 commit + `sha256`；新增空/HTML/零产出/非法 CIDR 校验。
- Clash 解析只对 IP 规则剥离 `no-resolve`，保留正则中的逗号。
- 规则类型映射收敛到 `rule_types.py`。
- 新增 `.github/workflows/ci.yml`，发布流程先跑 lint/测试并强制全量 `.srs` 编译。
- `cloudflare` 启用 sing-box 输出，新增 `cloudflare.srs`。

## 预防措施与日志

- 关键路径已记录：处理文件与开关、远程拉取 URL/字节数/耗时、规则摘要、`sing-box` 命令退出码/耗时/stderr、产物路径与缺失错误。
- 回归用例：`tests/test_remote_rules.py`（sha256、空/HTML/零产出、逗号正则、非法 CIDR）、`tests/test_convert.py`（严格模式、产物缺失）、`tests/test_rule_types.py`（映射一致性）。
- CI/发布门禁已覆盖 lint、pytest、`--require-sing-box` 与产物存在性检查。
