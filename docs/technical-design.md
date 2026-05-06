# SDD-Agent-WorkflowEngine 技术设计

## 技术定位

本项目是 VS Code 本地 SDD Agent 运行时。

系统读取 `.sdd` 文档和节点配置，按固定工作流调度多个 Agent，在本地工作区完成设计、实现、审查、测试和文档回写。

## 技术架构

| 层 | 技术 | 职责 |
|---|---|---|
| VS Code 插件 | TypeScript | 插件入口、命令、配置、Webview、本地进程管理 |
| SDD 运行控制台 | React | 固定流程运行台、节点状态、日志、Git diff、报告 |
| Agent 运行时 | Python + LangGraph | 固定工作流、Agent 调度、重试、回退、检查点 |
| AI / RAG | OpenAI SDK + LangChain | 模型调用、向量嵌入、文档检索、结构化输出 |
| 本地执行器 | Go | 文件读写、项目搜索、Git diff、命令执行、权限控制 |
| 存储 | SQLite + 文件系统 | 运行状态、RAG 元数据、约束包、门禁结果、文档产物 |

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
  A[VS Code 插件] --> B[SDD 运行控制台]
  A --> C[Agent 运行时]
  C --> D[工作流运行器]
  C --> E[Agent 注册表]
  C --> F[上下文引擎]
  C --> G[门禁引擎]
  C --> H[RAG 服务]
  C --> I[Skill 解析器]
  C --> J[产物写入器]
  C --> K[本地执行器]
  K --> L[工作区]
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
  participant Runtime as Agent 运行时
  participant Executor as 本地执行器
  participant Model as OpenAI API

  User->>VSCode: 运行任务
  VSCode->>Runtime: 启动运行
  Runtime->>Executor: 读取文档、Git diff、文件
  Executor-->>Runtime: 工作区事实
  Runtime->>Runtime: 上下文重置
  Runtime->>Model: 调用 Agent
  Model-->>Runtime: 节点输出
  Runtime->>Runtime: 自动门禁
  Runtime->>Executor: 写产物 / 改文件 / 跑测试
  Runtime-->>VSCode: 推送事件
```

## 固定工作流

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
  G -->|通过| H[test]
  G -->|问题| F
  H -->|通过| I[documentation]
  H -->|失败| F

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
| `task` | 文档 Agent | `task-summary.md` | 当前节点重试 |
| `product_design` | 产品 Agent | `product-design.md` | 当前节点重试 |
| `technical_design` | 技术 Agent | `technical-design.md` | 当前节点重试 |
| `uiux_design` | UI/UX Agent | `uiux-design.md` | 当前节点重试 |
| `context` | 上下文 Agent | `context-pack.md/json` | 当前节点重试 |
| `implementation` | 实现 Agent | 文件改动、实现摘要 | 当前节点重试 |
| `review` | 审查 Agent | `review.md` | `implementation` |
| `test` | 测试 Agent | `test-report.md` | `implementation` |
| `documentation` | 文档 Agent | `execution-report.md` | 当前节点重试 |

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

## 运行时核心

| 组件 | 职责 |
|---|---|
| `WorkflowRunner` | 执行固定工作流、处理重试和回退 |
| `AgentRegistry` | 注册并调用各节点 Agent |
| `GroundingEngine` | 生成 `constraint-pack.json` |
| `GateEngine` | 生成 `gate-result.json` 并决定路由 |
| `RagService` | 索引和检索项目文档 |
| `SkillResolver` | 读取 `.skills/*/SKILL.md` |
| `ArtifactWriter` | 写入文档、日志和运行产物 |
| `CheckpointStore` | 保存运行状态和恢复点 |

## 上下文重置

每个节点执行前读取：

- `task.md` 和节点绑定文档
- `.skills/*/SKILL.md`
- RAG 检索片段
- Git status、Git diff、变更文件
- 测试输出和历史运行产物

输出：

```text
.sdd/runs/latest/constraints/<node-id>.json
```

## 自动门禁

每个节点执行后检查：

- 输出格式
- 文档约束
- Skill 检查清单
- Git diff 和文件事实
- 测试结果

输出：

```text
.sdd/runs/latest/gates/<node-id>.json
```

## 本地执行器

本地执行器提供本机能力：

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

## VS Code 插件

主要命令：

- `sdd.createTask`
- `sdd.openConsole`
- `sdd.runTask`
- `sdd.pauseRun`
- `sdd.resumeRun`
- `sdd.stopRun`
- `sdd.reindexRag`

SDD 运行控制台展示：

- 节点状态
- 当前节点配置
- 绑定文档
- 日志和工具调用
- Git diff
- 测试输出
- 门禁结果
- 最终报告

## MVP 实施顺序

1. VS Code 插件 + SDD 运行控制台
2. `.sdd` 目录和任务模板
3. 工作流运行器
4. 本地执行器文件、Git、命令能力
5. Skill 解析器
6. RAG 服务
7. 上下文引擎
8. 门禁引擎
9. 九个 Agent 节点
10. 审查/测试回退到实现节点
11. `execution-report.md` 和 SDD 运行控制台展示
