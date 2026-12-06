# SSOT 注册表（Single Source of Truth Registry）

项目里**"同一件事的唯一入口"**的登记表。配合 [`AGENTS.md`](../AGENTS.md) 的 `Single Source of Truth 原则` 章节使用。

**改动前必查本表**：确认要做的判断 / 操作 / 数据读取是否已有登记。
- 已有登记 → 直接复用，需求不满足时改那一个入口，不得在调用侧绕开。
- 未登记但会跨模块复用 → 抽到公共模块后在此登记一行。

---

## 判断类（Checks）

> 同一个判断只能有一个实现入口。

| 判断内容 | 唯一入口 | 所在文件 |
|---------|---------|---------|

## 加载 / 合并 / 规范化类（Load & Transform）

> 同一次数据加载或规范化只能有一个实现入口。

| 操作内容 | 唯一入口 | 所在文件 |
|---------|---------|---------|
| 远程社区规则拉取与多格式解析 | `load_remote_rules` | `remote_rules.py` |
| 规则块规范化与跨源去重合并 | `merge_rules` | `rule_merger.py` |
| sing-box / Clash 规则集编译与导出 | `compile_ruleset_file` | `convert.py` |
| 规则类型与目标格式映射 | `RULE_TYPE_ORDER` / `SINGBOX_FIELD_MAP` / `CLASH_FIELD_MAP` / `CLASH_TYPE_MAP` | `rule_types.py` |

## 副作用类（Side Effects）

> 同一类副作用（写日志、发通知、apply 资源等）只能有一个实现入口。

| 副作用内容 | 唯一入口 | 所在文件 |
|----------|---------|---------|

## 数据源类（Data Sources）

> 同一份数据（配置、清单、映射表等）只能有一个读取入口。

| 数据内容 | 唯一入口 | 所在文件 |
|---------|---------|---------|
