# SDD-Agent-WorkflowEngine 技术设计

## 技术定位

本项目是 VS Code 本地 SDD Agent Runtime。

系统读取 `.sdd` 文档和节点配置，按固定 Workflow 调度多个 Agent，在本地工作区完成设计、实现、Review、Test 和文档回写。

## 技术架构

| 层 | 技术 | 职责 |
|---|---|---|
| VS Code Extension | TypeScript | 插件入口、命令、配置、Webview、本地进程管理 |
| SDD Run Console | React | 固定流程运行台、节点状态、日志、Git diff、报告 |
| Agent Runtime | Python + LangGraph | 固定 Workflow、Agent 调度、重试、回退、Checkpoint |
| AI / RAG | OpenAI SDK + LangChain | 模型调用、Embedding、文档检索、结构化输出 |
| Local Executor | Go | 文件读写、项目搜索、Git diff、命令执行、权限控制 |
| Storage | SQLite + 文件系统 | 运行状态、RAG 元数据、约束包、Gate 结果、文档产物 |

## 系统模块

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
  A[VS Code Extension] --> B[SDD Run Console]
  A --> C[Agent Runtime]
  C --> D[Workflow Runner]
  C --> E[Agent Registry]
  C --> F[Grounding Engine]
  C --> G[Gate Engine]
  C --> H[RAG Service]
  C --> I[Skill Resolver]
  C --> J[Artifact Writer]
  C --> K[Local Executor]
  K --> L[Workspace]
  K --> M[Git]
  K --> N[Terminal]
  C --> O[SQLite]
  C --> P[.sdd Artifacts]
  C --> Q[OpenAI API]

  classDef ide fill:#dbeafe,stroke:#2563eb,color:#172033
  classDef runtime fill:#dcfce7,stroke:#16a34a,color:#172033
  classDef exec fill:#fef3c7,stroke:#d97706,color:#172033
  classDef data fill:#ede9fe,stroke:#7c3aed,color:#172033
  classDef external fill:#fce7f3,stroke:#db2777,color:#172033

  class A,B ide
  class C,D,E,F,G,H,I,J runtime
  class K,L,M,N exec
  class O,P data
  class Q external
```

## 执行流程

```mermaid
---
config:
  theme: base
  themeVariables:
    fontFamily: "Inter, ui-sans-serif, system-ui"
    primaryTextColor: "#172033"
    actorBkg: "#dbeafe"
    actorBorder: "#2563eb"
    actorTextColor: "#172033"
    activationBkgColor: "#dcfce7"
    activationBorderColor: "#16a34a"
    signalColor: "#475569"
    signalTextColor: "#172033"
    noteBkgColor: "#fef3c7"
    noteTextColor: "#172033"
---
sequenceDiagram
  autonumber
  participant User
  participant VSCode as VS Code
  participant Runtime as Agent Runtime
  participant Executor as Local Executor
  participant Model as OpenAI API

  User->>VSCode: 运行任务
  VSCode->>Runtime: 启动运行
  Runtime->>Executor: 读取文档、Git diff、文件
  Executor-->>Runtime: 工作区事实
  Runtime->>Runtime: Grounding Reset
  Runtime->>Model: 调用 Agent
  Model-->>Runtime: 节点输出
  Runtime->>Runtime: Auto Gate
  Runtime->>Executor: 写产物 / 改文件 / 跑测试
  Runtime-->>VSCode: 推送事件
```

## 固定 Workflow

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
  A[task] --> B[product_design]
  B --> C[technical_design]
  C --> D[uiux_design]
  D --> E[context]
  E --> F[implementation]
  F --> G[review]
  G -->|pass| H[test]
  G -->|issues| F
  H -->|pass| I[documentation]
  H -->|fail| F

  classDef spec fill:#dbeafe,stroke:#2563eb,color:#172033
  classDef design fill:#dcfce7,stroke:#16a34a,color:#172033
  classDef context fill:#fef3c7,stroke:#d97706,color:#172033
  classDef exec fill:#fce7f3,stroke:#db2777,color:#172033
  classDef gate fill:#ede9fe,stroke:#7c3aed,color:#172033

  class A spec
  class B,C,D design
  class E context
  class F,I exec
  class G,H gate
```

| 节点 | Agent | 输出 | 失败路由 |
|---|---|---|---|
| `task` | Doc Agent | `task-summary.md` | 当前节点重试 |
| `product_design` | Product Agent | `product-design.md` | 当前节点重试 |
| `technical_design` | Technical Agent | `technical-design.md` | 当前节点重试 |
| `uiux_design` | UI/UX Agent | `uiux-design.md` | 当前节点重试 |
| `context` | Context Agent | `context-pack.md/json` | 当前节点重试 |
| `implementation` | Implementation Agent | 文件改动、实现摘要 | 当前节点重试 |
| `review` | Review Agent | `review.md` | `implementation` |
| `test` | Test Agent | `test-report.md` | `implementation` |
| `documentation` | Doc Agent | `execution-report.md` | 当前节点重试 |

## 数据目录

```text
.sdd/
  config.yaml
  tasks/<task-id>/
    task.md
    task-summary.md
    product-design.md
    technical-design.md
    uiux-design.md
    context-pack.md
    context-pack.json
    implementation-summary.md
    review.md
    test-report.md
    execution-report.md
  runs/latest/
    run.json
    events.jsonl
    constraints/<node-id>.json
    gates/<node-id>.json

.skills/<skill-name>/SKILL.md
```

## 配置

`.sdd/config.yaml`：

```yaml
version: 1
model:
  provider: openai
  default: gpt-5.4
workflow:
  type: fixed-sdd
nodes:
  implementation:
    maxRetries: 2
    fileWriteMode: auto
    commandMode: ask
    skills:
      - react-ui
    rag:
      - project-docs
    gates:
      - schema
      - document
      - skill
      - fact
```

## Runtime 核心

| 组件 | 职责 |
|---|---|
| `WorkflowRunner` | 执行固定 Workflow、处理重试和回退 |
| `AgentRegistry` | 注册并调用各节点 Agent |
| `GroundingEngine` | 生成 `constraint-pack.json` |
| `GateEngine` | 生成 `gate-result.json` 并决定路由 |
| `RagService` | 索引和检索项目文档 |
| `SkillResolver` | 读取 `.skills/*/SKILL.md` |
| `ArtifactWriter` | 写入文档、日志和运行产物 |
| `CheckpointStore` | 保存运行状态和恢复点 |

## Grounding Reset

每个节点执行前读取：

- `task.md` 和节点绑定文档
- `.skills/*/SKILL.md`
- RAG 检索片段
- Git status、Git diff、changed files
- Test 输出和历史运行产物

输出：

```text
.sdd/runs/latest/constraints/<node-id>.json
```

## Auto Gate

每个节点执行后检查：

- 输出格式
- 文档约束
- Skill 检查清单
- Git diff 和文件事实
- Test 结果

输出：

```text
.sdd/runs/latest/gates/<node-id>.json
```

## Local Executor

Local Executor 提供本机能力：

- 读取文件
- 写入文件
- 搜索项目
- 获取 Git status 和 diff
- 执行命令
- 写入运行产物
- 控制高风险操作权限

默认权限：

| 操作 | 策略 |
|---|---|
| 读取工作区文件 | 自动 |
| 写入 `.sdd` 产物 | 自动 |
| 修改源码文件 | 按节点配置 |
| 执行测试命令 | 询问 |
| 安装依赖、删除文件、Git 历史操作 | 强制确认 |

## VS Code Extension

主要命令：

- `sdd.createTask`
- `sdd.openConsole`
- `sdd.runTask`
- `sdd.pauseRun`
- `sdd.resumeRun`
- `sdd.stopRun`
- `sdd.reindexRag`

SDD Run Console 展示：

- 节点状态
- 当前节点配置
- 绑定文档
- 日志和工具调用
- Git diff
- Test 输出
- Gate 结果
- 最终报告

## MVP 实施顺序

1. VS Code Extension + SDD Run Console
2. `.sdd` 目录和任务模板
3. Workflow Runner
4. Local Executor 文件、Git、命令能力
5. Skill Resolver
6. RAG Service
7. Grounding Engine
8. Gate Engine
9. 九个 Agent 节点
10. Review/Test 回退到 Implementation
11. `execution-report.md` 和 SDD Run Console 展示
