# SDD-Agent-Harness 技术设计

## 技术定位

SDD-Agent-Harness 是 VS Code 本地多 Agent 工作流编排工具。核心运行时使用 Python + LangGraph，本地执行层使用 Go，VS Code 插件和 Webview 使用 TypeScript。

系统读取 Spec 文档、节点配置、Skill、知识库和工作区事实，按 Pipeline 编排多个 Agent。每个节点经过依赖解析、上下文构建、模型选择、Agent 执行、检测限制、证据采集、门禁决策和路由处理。

## 代码分层

```text
apps/runtime-py   Python runtime，负责 LangGraph 编排、Agent 调用、状态和 Gate
apps/executor-go  Go executor，负责文件、Git、命令、diff 和测试执行
apps/extension    TypeScript VS Code 插件壳
apps/webview      TypeScript Webview UI
```

## 架构

```mermaid
---
config:
  theme: base
  themeVariables:
    fontFamily: "Inter, ui-sans-serif, system-ui"
    primaryTextColor: "#172033"
    lineColor: "#64748b"
---
flowchart LR
  A[VS Code Extension] --> B[Run Console]
  A --> C[Workflow Runtime]
  C --> D[WorkflowOrchestrator]
  C --> E[DependencyResolver]
  C --> F[ContextBuilder]
  C --> G[ModelRouter]
  C --> H[AgentExecutor]
  C --> I[HarnessRunner]
  I --> J[CheckRegistry]
  I --> K[EvidenceStore]
  I --> L[GateEngine]
  C --> M[LocalExecutor]
  M --> N[Workspace]
  M --> O[Git]
  M --> P[Terminal]
  C --> Q[SQLite]
  C --> R[.sdd Artifacts]
  G --> S[OpenAI API]

  classDef ide fill:#dbeafe,stroke:#2563eb,color:#172033
  classDef runtime fill:#dcfce7,stroke:#16a34a,color:#172033
  classDef harness fill:#e0f2fe,stroke:#0284c7,color:#172033
  classDef exec fill:#fef3c7,stroke:#d97706,color:#172033
  classDef data fill:#ede9fe,stroke:#7c3aed,color:#172033
  classDef external fill:#fce7f3,stroke:#db2777,color:#172033

  class A,B ide
  class C,D,E,F,G,H runtime
  class I,J,K,L harness
  class M,N,O,P exec
  class Q,R data
  class S external
```

| 组件 | 职责 |
|---|---|
| `WorkflowOrchestrator` | 编排 Stage、Agent、依赖、模型、限制和路由 |
| `DependencyResolver` | 解析 Spec 文档、Skill、知识库、Git facts 和文件事实 |
| `ContextBuilder` | 基于依赖构建上下文和约束包 |
| `ModelRouter` | 解析模型档位、预算、重试策略和运行覆盖 |
| `AgentExecutor` | 调用节点 Agent 并解析结构化输出 |
| `HarnessRunner` | 执行检测限制、证据采集和门禁 |
| `CheckRegistry` | 运行本地检查、命令检查和模型审核检查 |
| `EvidenceStore` | 保存日志、diff、审核发现、文件引用和证据索引 |
| `GateEngine` | 生成门禁决策和下一步路由 |
| `LocalExecutor` | 执行文件、搜索、Git 和命令能力 |

## 默认 Pipeline

| Stage | Agent | 产物 | 失败路由 |
|---|---|---|---|
| `spec` | `spec-agent` | `spec.md` | `retry-current` |
| `plan` | `plan-agent` | `plan.md` | `retry-current` |
| `build` | `build-agent` | Git diff、`build-summary.md` | `retry-current` |
| `verify` | `verify-agent` | `verify-report.md` | `rollback-to-build` |
| `report` | `report-agent` | `execution-report.md` | `retry-current` |

## 节点生命周期

```text
resolve dependencies
build context
select model
run agent
write artifacts
run checks and limits
collect evidence
make gate decision
route next stage
```

## 配置 Schema

`.sdd/config.yaml`：

```yaml
version: 1

workflow:
  type: sdd-agent-harness
  stages: [spec, plan, build, verify, report]

model:
  provider: openai
  defaultProfile: balanced
  profiles:
    lowCost:
      name: gpt-5.4-mini
      temperature: 0.2
      maxInputTokens: 64000
      maxOutputTokens: 4000
      maxCostUsd: 0.05
    balanced:
      name: gpt-5.4
      temperature: 0.2
      maxInputTokens: 128000
      maxOutputTokens: 8000
      maxCostUsd: 0.25
    code:
      name: gpt-5.4-codex
      temperature: 0.1
      maxInputTokens: 192000
      maxOutputTokens: 12000
      maxCostUsd: 0.50
    review:
      name: gpt-5.4
      temperature: 0
      maxInputTokens: 128000
      maxOutputTokens: 8000
      maxCostUsd: 0.20

nodes:
  build:
    agent: build-agent
    model: code
    dependencies:
      include: [task, spec, plan, skills, knowledge-base, git-diff]
    context:
      maxTokens: 120000
    harness:
      checks: [schema, skill, fact, diff-scope]
      commands:
        - npm run lint
      limits:
        maxChangedFiles: 8
        maxRetries: 2
        requirePlanScope: true
    gate:
      onFailure: retry-current

  verify:
    agent: verify-agent
    model: review
    dependencies:
      include: [spec, plan, build-summary, git-diff, test-output]
    context:
      maxTokens: 128000
    harness:
      checks: [schema, requirements, security, maintainability, command, test]
      commands:
        - npm test -- --runInBand
      limits:
        requireAllRequiredChecks: true
        blockOnSecurityFinding: true
    gate:
      onFailure: rollback-to-build
```

## 检测类型

| 类型 | 示例 |
|---|---|
| Deterministic | `schema`、`document`、`skill`、`fact`、`diff-scope`、`traceability` |
| Command | `npm run lint`、`npm test`、`go test ./...` |
| Model Review | `requirements`、`security`、`maintainability`、`failure-analysis` |
| Policy Limit | `budget`、`permission`、`file-limit`、`command-limit` |

## 门禁结果

```json
{
  "stageId": "verify",
  "decision": "rollback-to-build",
  "reason": "required test check failed",
  "failedChecks": ["test"],
  "evidence": ["logs/verify-test.log"],
  "nextStage": "build"
}
```

## 数据目录

```text
.sdd/
  config.yaml
  tasks/<task-id>/
    task.md
    spec.md
    plan.md
    build-summary.md
    verify-report.md
    execution-report.md
  runs/<run-id>/
    run.json
    events.jsonl
    dependencies/<stage-id>.json
    constraints/<stage-id>.json
    harnesses/<stage-id>.json
    gates/<stage-id>.json
    logs/
    evidence/
```

## 事件模型

```json
{"type":"run.started","runId":"RUN-001","taskId":"TASK-001"}
{"type":"stage.started","stageId":"build"}
{"type":"dependencies.resolved","stageId":"build","sources":["task","spec","plan","skills","knowledge-base","git-diff"]}
{"type":"model.selected","stageId":"build","profile":"code","model":"gpt-5.4-codex"}
{"type":"check.finished","stageId":"verify","checkId":"test","status":"failed"}
{"type":"gate.decided","stageId":"verify","decision":"rollback-to-build"}
```

## 本地执行权限

| 操作 | 默认策略 |
|---|---|
| 读取工作区文件 | 自动 |
| 写入 `.sdd` 产物 | 自动 |
| 修改源码文件 | 按节点配置 |
| 执行 lint、typecheck、test | 按节点配置 |
| 安装依赖、删除文件、Git 历史操作 | 用户确认 |

## MVP 实施顺序

1. VS Code Extension + Run Console
2. `.sdd` 目录、任务模板和运行目录
3. `WorkflowOrchestrator`
4. `DependencyResolver`
5. `ContextBuilder`
6. `ModelRouter`
7. `LocalExecutor`
8. `HarnessRunner` + `CheckRegistry`
9. `EvidenceStore` + `GateEngine`
10. 5 个默认 Agent
11. Verify 到 Build 的修复循环
12. `execution-report.md` 回写

## 参考文档

- [核心设计](harness-design.md)
- [产品规格](product.md)
- [架构图](architecture-diagrams.md)
