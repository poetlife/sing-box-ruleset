# 验证与评测指南（Evaluation）

本文档是本项目**程序化验证体系**的总览与执行入口，贯穿新功能开发、对话纠偏、代码重构、需求变更、缺陷修复与线上进化回流的全生命周期。

> **概念与载体**：
> Evaluation 的核心是把「什么算做对了」程序化为可重复执行的自动裁判，**不绑定单一测试形态**——载体可以是单元测试、集成测试、黑盒/E2E 校验、评测基准或运行期脚本，按任务性质选用最直接可靠的载体。单元测试编写规范另见 [`docs/testing.md`](./testing.md)。

## 验证分层与载体映射

所有需求验证目标与对话中纠正的关键约束，均按可程序化程度分层并映射到本项目的实际载体：

| 层级 | 适用场景 | 本项目实际载体与路径 |
|------|----------|----------------------|
| **L1 确定性断言** | YAML 规则源格式与字段合法性、SingBox/Clash 转换不变量、输出 JSON/YAML 结构契约、`sing-box rule-set compile` 二进制编译退出码与产物完整性、代码静态检查 | `tests/`（pytest 单元/集成校验）+ `ruff check .` + `uv run python convert.py --require-sing-box`（100% 程序化，硬门禁；由 `.github/workflows/ci.yml` 与发布流程执行） |
| **L2 评测与评分** | 非确定性输出、自动化域名分类准确率等（按需使用） | 暂未启用；按需在 `evals/benchmarks/` 建立固定数据集 + 评分脚本 + 通过阈值 |
| **L3 最小人工核验** | 确实无法客观程序化的客户端实际分流体感与网络环境核验 | 显式记录在对应 `docs/design/<module>.md`，控制在最小集合 |
| **运行期验证** | 离线无法覆盖的发布链路或真实客户端加载指标（交接 [`docs/evolution/registry.md`](./evolution/registry.md)） | 暂未启用；按需在 `evals/runtime/` 建立可复跑检查脚本 |

> 优先复用项目既有的测试框架与目录（`tests/`）；仅当存在独立的评测集、黑盒脚本或运行期验证脚本时，按需建立 `evals/` 目录集中存放。

## 运行命令

```bash
# 运行全量验证（交付、重构与回归默认入口；本机需安装 sing-box CLI，并需联网拉取锁定的远程规则）
uv run ruff check . && uv run pytest && uv run python convert.py --require-sing-box

# 仅运行 L1 快速确定性验证（无网络、无 sing-box 依赖）
uv run ruff check . && uv run pytest

# 按模块或用例名运行单个验证
uv run pytest tests/test_<module>.py -k <test_name>
```

## CI 门禁

| 触发 | 工作流 | 门禁 |
|------|--------|------|
| push 到 `main`、Pull Request | `.github/workflows/ci.yml` | `ruff check .` + `pytest`；通过后用固定版本 `sing-box` 执行 `convert.py --require-sing-box`，并上传 `output/` 产物 |
| 推送 Git Tag | `.github/workflows/release.yml` | 同样先跑 lint/测试，再执行必须产出 `.srs` 的全量编译与产物存在性检查，最后发布 Release |
| 本地提交前 | 手动 | 至少执行 `uv run ruff check . && uv run pytest`；涉及产物逻辑时再跑 `--require-sing-box` |

> 测试与规则新增：在 `tests/` 下以 `test_*.py` 落地；修复远程解析、产物映射或发布链路缺陷时，必须同时补一个可复跑的回归用例。

## 结果判读规范

程序化验证面向 Agent 自闭环与无人值守回归设计：

- **退出码**：`0` 表示全部达标；非 `0` 表示存在未通过项。
- **失败诊断**：输出必须标明失败的目标/用例标识、预期条件、实际观察值及关键上下文（如规则文件名、规则键、子进程 stderr），使 AI 能直接据此修复。
- **结构化摘要**（推荐）：L2 评测或批量验收输出 JSON/表格摘要（通过率、关键指标、与基线差值），便于跨提交与跨周期对比。

## 全生命周期演进规则

验证资产随项目持续演化，变更权限与 [`AGENTS.md`](../AGENTS.md) 中的 `project-stage` 保持一致：

1. **目标可前置，也可随协作生长**：开工前能明确的验证目标先形式化并程序化；与 AI 对话协作中纠正的错误逻辑，当场补充为程序化验证锁死，不靠聊天记忆维持正确性。
2. **需求不变，裁判不动**：重构、性能优化或内部实现替换时，既有验证资产为只读回归裁判；全量通过即自动证明未破坏既有行为，无需人工逐项复判。
3. **需求变更，验证同步演化**：若用户明确变更对外行为，先按 `project-stage`（当前为 `confirm`）说明破坏性影响面与迁移方式并获用户确认，再同步更新 spec 与对应验证用例。
4. **排障与进化必须沉淀回归**：每次通过 [`docs/debugging/registry.md`](./debugging/registry.md) 修复故障或通过 [`docs/evolution/registry.md`](./evolution/registry.md) 落地改进，必须将对应失败模式沉淀为可复跑的回归验证，防止复发。
5. **禁止无依据降标**：任何阶段严禁为让代码"变绿"而删减/跳过既有验证、放宽阈值或用 mock 绕开待验证的核心逻辑。
