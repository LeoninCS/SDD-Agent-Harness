# SDD-Agent-Harness

SDD-Agent-Harness 是一个基于 Spec 文档、Skill 和知识库的多 Agent 工作流编排引擎。它为每个节点配置独立 Agent、依赖源、模型和检测限制，让 AI 开发过程可观察、可验证、可回退。

## 技术方案

```text
apps/runtime-py   Python runtime + LangGraph 编排
apps/executor-go  Go executor，负责文件、Git、命令和测试执行
apps/extension    TypeScript VS Code 插件壳
apps/webview      TypeScript Webview UI
```

Python runtime 负责读取 `.sdd/config.yaml`、管理 Agent graph、维护运行状态和 Gate 路由。Go executor 负责稳定执行本地能力，并把结果返回给 runtime。VS Code 插件负责命令入口、运行台和日志展示。

## 本地运行

安装 Python runtime 依赖：

```bash
npm run runtime:deps
```

运行 runtime：

```bash
npm run runtime -- run --task TASK-001
```

检查 Go executor：

```bash
npm run executor -- status
```

## 核心机制

- 多 Agent 编排：节点按 Pipeline 执行，每个节点绑定专属 Agent 和路由规则。
- 节点依赖：每个节点声明依赖的 Spec 文档、Skill、知识库和 Git facts。
- 节点模型：每个节点配置模型档位、Token 预算、成本上限和重试策略。
- 检测限制：每个节点配置 checks、commands、limits 和 gate。

## 默认 Pipeline

```text
Spec -> Plan -> Build -> Verify -> Report
                 ^        |
                 |--------|
```

默认流程包含五个节点，每个节点都有固定 Agent、职责、上下文依赖、产物和 Harness 检查。

| 节点 | Agent | 做什么 | 核心依赖 | Harness 检查 | 产物 |
|---|---|---|---|---|---|
| `spec` | `spec-agent` | 读取任务输入，生成需求规格、约束和验收标准。 | `task.md`、产品 Skill、需求知识库 | `schema`、`document`、`skill`、`fact`、`traceability` | `spec.md` |
| `plan` | `plan-agent` | 基于规格生成技术方案、文件范围、执行步骤和测试策略。 | `spec.md`、技术 Skill、架构知识库 | `schema`、`document`、`skill`、`fact`、`traceability` | `plan.md` |
| `build` | `build-agent` | 按方案修改代码或生成补丁，并记录实现摘要。 | `spec.md`、`plan.md`、代码 Skill、Git diff | `schema`、`skill`、`fact`、`diff-scope`、`command`、`file-limit` | Git diff、`build-summary.md` |
| `verify` | `verify-agent` | 执行测试、审查实现、归因失败，并给出质量结论。 | `spec.md`、`plan.md`、测试 Skill、测试日志 | `schema`、`requirements`、`security`、`maintainability`、`command`、`test` | `verify-report.md` |
| `report` | `report-agent` | 汇总 Spec、Plan、Build、Verify 和 Gate 结果，生成执行报告。 | Spec 产物、Harness 结果、Gate 结果 | `schema`、`document`、`traceability`、`fact` | `execution-report.md` |

## 节点配置示例

```yaml
nodes:
  build:
    agent: build-agent
    model: code
    dependencies:
      include: [task, spec, plan, skills, knowledge-base, git-diff]
    harness:
      checks: [schema, skill, fact, diff-scope]
      commands:
        - npm run lint
      limits:
        maxChangedFiles: 8
        requirePlanScope: true
    gate:
      onFailure: retry-current
```

## 文档

- [产品规格](docs/product.md)
- [核心设计](docs/harness-design.md)
- [技术设计](docs/technical-design.md)
- [架构图](docs/architecture-diagrams.md)
