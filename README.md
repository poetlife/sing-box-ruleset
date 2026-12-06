# sing-box-ruleset

[![ci](https://github.com/poetlife/sing-box-ruleset/actions/workflows/ci.yml/badge.svg)](https://github.com/poetlife/sing-box-ruleset/actions/workflows/ci.yml)
[![release](https://github.com/poetlife/sing-box-ruleset/actions/workflows/release.yml/badge.svg)](https://github.com/poetlife/sing-box-ruleset/actions/workflows/release.yml)

原本的 sing-box 规则只能使用 JSON，配置繁琐且不支持注释。本仓库收集规则集，用 YAML 标注维护，再转换为 sing-box 与 Clash.Meta / Mihomo 规则集。

## sing-box 规则

- [`mainland-only`](https://github.com/poetlife/sing-box-ruleset/releases/latest/download/mainland-only.srs) 仅在中国大陆可访问的站点
- [`proxy-only`](https://github.com/poetlife/sing-box-ruleset/releases/latest/download/proxy-only.srs) 必须走代理的站点
- [`cloudflare`](https://github.com/poetlife/sing-box-ruleset/releases/latest/download/cloudflare.srs) Cloudflare CDN IP 段

## Clash.Meta / Mihomo 规则

- [`mainland-only`](https://github.com/poetlife/sing-box-ruleset/releases/latest/download/clash-mainland-only.yaml) 仅在中国大陆可访问的站点
- [`proxy-only`](https://github.com/poetlife/sing-box-ruleset/releases/latest/download/clash-proxy-only.yaml) 必须走代理的站点
- [`cloudflare`](https://github.com/poetlife/sing-box-ruleset/releases/latest/download/clash-cloudflare.yaml) Cloudflare CDN IP 段

## 编译

```bash
uv sync

# 本地编译：未安装 sing-box CLI 时仍会生成 JSON / Clash YAML，并跳过 .srs
uv run python convert.py

# CI/发布同款严格模式：缺 sing-box 或任一产物缺失都会失败
uv run python convert.py --require-sing-box
```

CI 与发布流程使用固定版本的 sing-box（当前 `1.14.7`），确保同一 Tag 的 `.srs` 可复现。规则类型与产物契约见 [`docs/design/convert.md`](docs/design/convert.md)。

## 远程社区规则

`rulesets/*.yml` 可以通过 `remote_rules` 在编译期吸收上游规则，并与本地 `rules` 合并去重。发布链路要求 URL 固定到上游 commit，并用 `sha256` 锁定内容，避免同一 Tag 重编时产物漂移。字段与失败语义见 [`docs/design/remote-rules.md`](docs/design/remote-rules.md)。

## clash-verge-rev 使用示例

```yaml
# 省略了节点等部分内容
rule-providers:
    mainland-only:
        behavior: classical
        interval: 259200
        type: http
        url: https://github.com/poetlife/sing-box-ruleset/releases/latest/download/clash-mainland-only.yaml
    proxy-only:
        behavior: classical
        interval: 259200
        type: http
        url: https://github.com/poetlife/sing-box-ruleset/releases/latest/download/clash-proxy-only.yaml
# 引用集合规则
rules:
    - RULE-SET,mainland-only,DIRECT
```

## 验证

```bash
uv run ruff check .
uv run pytest
```

push 到 `main` 与 Pull Request 会执行 lint、单元测试和固定版本 sing-box 的全量编译；Tag 发布前也会先跑同一套门禁。详见 [`docs/evaluation.md`](docs/evaluation.md)。

## reference

1. https://github.com/Chocolate4U/Iran-sing-box-rules/tree/main
2. https://github.com/Dreista/sing-box-rule-set-cn
3. https://github.com/v2fly/domain-list-community
