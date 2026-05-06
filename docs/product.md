# SDD-Agent-WorkflowEngine 产品规格

## 定位

SDD Agent Workflow Engine 是一款 VS Code 本地开发者工具。

核心：**以 SDD 文档为事实源，以固定 Workflow 为执行协议，以多 Agent 为执行单元，在 VS Code 内完成开发闭环。**

用户维护 Markdown 文档，系统按固定 Workflow 自动完成设计、实现、Review、Test 和文档回写。

## 核心闭环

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
  A[SDD Docs] --> B[固定 Workflow]
  B --> C[多 Agent 执行]
  C --> D[代码改动]
  D --> E[Review]
  E --> F[Test]
  F --> G[文档回写]
  G --> A

  classDef docs fill:#dbeafe,stroke:#2563eb,color:#172033
  classDef workflow fill:#dcfce7,stroke:#16a34a,color:#172033
  classDef agent fill:#fef3c7,stroke:#d97706,color:#172033
  classDef gate fill:#ede9fe,stroke:#7c3aed,color:#172033

  class A,G docs
  class B workflow
  class C,D agent
  class E,F gate
```

## 目标用户

- 使用 VS Code 的个人开发者和小型团队
- 希望用 Markdown 管理需求、设计和验收标准
- 希望 AI 参与代码实现、Review、Test 和文档维护

## 核心问题

- AI 编程依赖临时对话，任务过程难沉淀
- Agent 容易偏离项目文档、代码现状和验收标准
- 设计、实现、Review、Test 和文档更新缺少稳定闭环
- 自动改代码和跑命令需要在 VS Code 内可观察、可确认、可恢复

## 固定 Workflow

一期流程固定：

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
  A[Task] --> B[Product Design]
  B --> C[Technical Design]
  C --> D[UI/UX Design]
  D --> E[Context]
  E --> F[Implementation]
  F --> G[Review]
  G -->|pass| H[Test]
  G -->|issues| F
  H -->|pass| I[Documentation]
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

## 节点与文档

| 节点 | Agent | 主要产物 | 职责 |
|---|---|---|---|
| Task | Doc Agent | `task-summary.md` | 解析 `task.md` |
| Product Design | Product Agent | `product-design.md` | 生成产品目标和验收口径 |
| Technical Design | Technical Agent | `technical-design.md` | 生成技术方案和风险 |
| UI/UX Design | UI/UX Agent | `uiux-design.md` | 生成页面结构和交互说明 |
| Context | Context Agent | `context-pack.md/json` | 收集 Docs、Skill、RAG、代码和 Git diff |
| Implementation | Implementation Agent | Git diff、`implementation-summary.md` | 修改代码或生成 patch |
| Review | Review Agent | `review.md` | 检查质量、需求满足度和项目规范 |
| Test | Test Agent | `test-report.md` | 推断并运行测试命令 |
| Documentation | Doc Agent | `execution-report.md` | 回写实现摘要、验收结果和遗留事项 |

## 核心机制

| 机制 | 作用 |
|---|---|
| SDD Docs | `.sdd` 是任务事实源，保存任务、设计、Context、Review、Test 和报告 |
| Skill | `.skills/<name>/SKILL.md` 定义任务步骤、输出格式和检查清单 |
| RAG | 检索项目文档和 Skill 文档，补充 Agent 上下文 |
| Grounding Reset | 节点执行前重新读取 Docs、Skill、RAG、Git diff、Test 输出和运行产物 |
| Auto Gate | 节点输出后校验格式、文档约束、Skill 检查清单、Git diff 和 Test 结果 |

## VS Code 形态

```mermaid
---
config:
  theme: base
  themeVariables:
    fontFamily: "Inter, ui-sans-serif, system-ui"
    primaryTextColor: "#172033"
    lineColor: "#64748b"
---
flowchart TD
  A[VS Code] --> B[Activity Bar]
  A --> C[Side Bar]
  A --> D[Editor Webview]
  A --> E[Markdown Editor]
  C --> F[Tasks / Runs / Skills / RAG]
  D --> G[SDD Run Console]
  E --> H[SDD Docs]

  classDef shell fill:#dbeafe,stroke:#2563eb,color:#172033
  classDef nav fill:#dcfce7,stroke:#16a34a,color:#172033
  classDef console fill:#fef3c7,stroke:#d97706,color:#172033
  classDef docs fill:#ede9fe,stroke:#7c3aed,color:#172033

  class A shell
  class B,C,F nav
  class D,G console
  class E,H docs
```

SDD Run Console 展示：

- 固定 Workflow 节点状态
- 当前节点绑定文档和配置
- Agent 日志和工具调用
- Git diff 和 Test 输出
- Auto Gate 结果和最终报告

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
    constraints/
    gates/

.skills/<skill-name>/SKILL.md
```

## MVP 范围

- VS Code 插件
- `.sdd` 任务目录
- 固定 SDD Workflow
- SDD Run Console
- Skill 读取
- RAG 检索
- Grounding Reset
- Auto Gate
- 本机文件修改和命令执行
- Review/Test 修复循环
- `execution-report.md`

## 验收标准

- 用户可以创建 `.sdd/tasks/<task-id>/task.md`
- 用户可以启动固定 SDD Workflow
- 每个节点可以读取绑定文档、Skill 和 RAG
- 每个节点执行前生成 `constraint-pack.json`
- 每个节点输出后生成 `gate-result.json`
- Implementation Agent 可以修改文件或生成 patch
- Review/Test 失败后可以回到 Implementation
- Doc Agent 可以生成 `execution-report.md`
- SDD Run Console 可以展示状态、日志、Git diff、Test 输出和报告
