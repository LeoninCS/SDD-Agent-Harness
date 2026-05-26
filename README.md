# SDD-Agent-Harness

SDD-Agent-Harness 是一个基于 Spec 文档、Skill 和知识库的多 Agent 工作流编排引擎。它为每个节点配置独立 Agent、依赖源、模型和检测限制，让 AI 开发过程可观察、可验证、可回退。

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

| Stage | Agent | 核心依赖 | 产物 |
|---|---|---|---|
| `spec` | `spec-agent` | `task.md`、产品 Skill、需求知识库 | `spec.md` |
| `plan` | `plan-agent` | `spec.md`、技术 Skill、架构知识库 | `plan.md` |
| `build` | `build-agent` | `spec.md`、`plan.md`、代码 Skill、Git diff | Git diff、`build-summary.md` |
| `verify` | `verify-agent` | `spec.md`、`plan.md`、测试 Skill、测试日志 | `verify-report.md` |
| `report` | `report-agent` | Spec 产物、Harness 结果、Gate 结果 | `execution-report.md` |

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
