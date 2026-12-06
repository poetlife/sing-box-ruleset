# 规则集编译（convert）

## 背景与目标

`rulesets/*.yml` 是人工维护、带注释的规则源；发布产物需要同时满足 sing-box 与 Clash.Meta / Mihomo 两种客户端格式。`convert.py` 负责读取规则源、吸收可选远程规则、合并去重，并生成可直接发布的产物。

本模块的目标是让「规则源 -> 产物」的过程可重复、可校验、失败可定位，而不是只生成文件。

## 输入契约

- 每个规则源是 YAML 文件，顶层可声明：
  - `sing-box` / `clash`：是否生成对应格式，缺省为 `false`。
  - `rules`：本地规则块列表。
  - `remote_rules`：可选远程规则源列表，语义见 [`remote-rules.md`](./remote-rules.md)。
- `rules` 中每个块使用内部规则类型作为键，值为字符串列表；具体类型见下方映射表。
- 不支持的规则键不得静默丢弃：必须记录 `WARNING`，且该键不会进入产物。
- 未知顶层字段必须记录 `WARNING`；两种输出都未启用时也必须告警，便于发现 `singbox` 之类的拼写错误。
- 同一规则源可以同时启用两种输出；也可以只启用一种。

## 输出契约

- `sources/<name>.json`：sing-box 规则源 JSON，包含 `version: 1` 与 `rules` 列表；规则类型按固定顺序输出。
- `output/<name>.srs`：由固定版本 `sing-box rule-set compile` 生成的二进制规则集。
- `output/clash-<name>.yaml`：Clash.Meta Classical 规则集，顶层为 `payload` 字符串列表。
- 产物文件名取自输入 YAML 的文件名（不含扩展名）；规则源目录当前按扁平结构使用。
- 空规则集可以生成空 `payload` / 空 `rules`，但不得出现“声明启用却完全没有产物”的情况。

## 规则类型映射

映射的唯一信源是 `rule_types.py`，解析器与导出器只能引用它，不得各自维护副本。

| 内部类型 | sing-box 输出字段 | Clash 类型 | 说明 |
|----------|-------------------|------------|------|
| `domain` | `domain` | `DOMAIN` | 精确域名 |
| `domain_suffix` | `domain_suffix` | `DOMAIN-SUFFIX` | 域名后缀 |
| `domain_keyword` | `domain_keyword` | `DOMAIN-KEYWORD` | 关键字 |
| `domain_regex` | `domain_regex` | `DOMAIN-REGEX` | 正则；Clash 规则行中的逗号必须保留 |
| `ip_cidr` | `ip_cidr` | `IP-CIDR` | IPv4 CIDR |
| `ip_cidr6` | `ip_cidr` | `IP-CIDR6` | sing-box 统一写回 `ip_cidr`，由 sing-box 区分地址族 |

## 失败语义

- YAML 解析失败、远程规则失败、规则值非法、规则源目录为空或产物缺失/为空时，编译必须失败并返回非零退出码，同时记录 `ERROR` 日志。
- 本机缺少 `sing-box` CLI 时默认记录 `WARNING` 并跳过 `.srs`（便于只生成 Clash/JSON 的本地开发）。
- `--require-sing-box` 用于 CI 与发布：缺少 CLI、编译非零退出码、命令成功但 `.srs` 缺失/为空都必须失败。
- Clash 产物写出后必须存在且非空；sing-box 规则源 JSON 同样必须存在且非空。

## 兼容性

- 不传命令行参数时，行为与旧版一致：读取 `rulesets/`，写入 `sources/` 与 `output/`。
- 未配置 `remote_rules` 的规则源保持原有编译结果。
- 为 `cloudflare.yml` 启用 sing-box 输出后，会新增 `cloudflare.srs`；这是新增产物，不删除或重命名既有产物。

## 验证

- 类型映射与反向映射：`tests/test_rule_types.py`
- 转换、产物结构与 CLI 失败语义：`tests/test_convert.py`
- 远程规则解析、过滤、校验与可复现约束：`tests/test_remote_rules.py`
- CI 门禁：`.github/workflows/ci.yml`（lint + pytest + 固定版本 sing-box 全量编译）
- 发布门禁：`.github/workflows/release.yml`（lint + pytest + `--require-sing-box` + 产物存在性检查）
