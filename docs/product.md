# SDD-Agent-WorkflowEngine 产品规格

## 定位

SDD Agent Workflow Engine 是一款 VS Code 本地开发者工具。

核心：**以 SDD 文档为事实源，以固定工作流为执行协议，以多 Agent 为执行单元，在 VS Code 内完成开发闭环。**

用户维护 Markdown 文档，系统按固定工作流自动完成设计、实现、审查、测试和文档回写。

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
  A[SDD 文档] --> B[固定工作流]
  B --> C[多 Agent 执行]
  C --> D[代码改动]
  D --> E[审查]
  E --> F[测试]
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
- 希望 AI 参与代码实现、审查、测试和文档维护

## 核心问题

- AI 编程依赖临时对话，任务过程难沉淀
- Agent 容易偏离项目文档、代码现状和验收标准
- 设计、实现、审查、测试和文档更新缺少稳定闭环
- 自动改代码和跑命令需要在 VS Code 内可观察、可确认、可恢复

## 固定工作流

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
  A[任务] --> B[产品设计]
  B --> C[技术设计]
  C --> D[UI/UX 设计]
  D --> E[上下文]
  E --> F[实现]
  F --> G[审查]
  G -->|通过| H[测试]
  G -->|问题| F
  H -->|通过| I[文档]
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

## 节点与文档

| 节点 | Agent | 主要产物 | 职责 |
|---|---|---|---|
| 任务 | 文档 Agent | `task-summary.md` | 解析 `task.md` |
| 产品设计 | 产品 Agent | `product-design.md` | 生成产品目标和验收口径 |
| 技术设计 | 技术 Agent | `technical-design.md` | 生成技术方案和风险 |
| UI/UX 设计 | UI/UX Agent | `uiux-design.md` | 生成页面结构和交互说明 |
| 上下文 | 上下文 Agent | `context-pack.md/json` | 收集文档、Skill、RAG、代码和 Git diff |
| 实现 | 实现 Agent | Git diff、`implementation-summary.md` | 修改代码或生成补丁 |
| 审查 | 审查 Agent | `review.md` | 检查质量、需求满足度和项目规范 |
| 测试 | 测试 Agent | `test-report.md` | 推断并运行测试命令 |
| 文档 | 文档 Agent | `execution-report.md` | 回写实现摘要、验收结果和遗留事项 |

## 核心机制

| 机制 | 作用 |
|---|---|
| SDD 文档 | `.sdd` 是任务事实源，保存任务、设计、上下文、审查、测试和报告 |
| Skill | `.skills/<name>/SKILL.md` 定义任务步骤、输出格式和检查清单 |
| RAG | 检索项目文档和 Skill 文档，补充 Agent 上下文 |
| 上下文重置 | 节点执行前重新读取文档、Skill、RAG、Git diff、测试输出和运行产物 |
| 自动门禁 | 节点输出后校验格式、文档约束、Skill 检查清单、Git diff 和测试结果 |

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
  A[VS Code] --> B[活动栏]
  A --> C[侧边栏]
  A --> D[编辑器 Webview]
  A --> E[Markdown 编辑器]
  C --> F[任务 / 运行 / Skills / RAG]
  D --> G[SDD 运行控制台]
  E --> H[SDD 文档]

  classDef shell fill:#dbeafe,stroke:#2563eb,color:#172033
  classDef nav fill:#dcfce7,stroke:#16a34a,color:#172033
  classDef console fill:#fef3c7,stroke:#d97706,color:#172033
  classDef docs fill:#ede9fe,stroke:#7c3aed,color:#172033

  class A shell
  class B,C,F nav
  class D,G console
  class E,H docs
```

SDD 运行控制台展示：

- 固定工作流节点状态
- 当前节点绑定文档和配置
- Agent 日志和工具调用
- Git diff 和测试输出
- 自动门禁结果和最终报告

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
- 固定 SDD 工作流
- SDD 运行控制台
- Skill 读取
- RAG 检索
- 上下文重置
- 自动门禁
- 本机文件修改和命令执行
- 审查/测试修复循环
- `execution-report.md`

## 验收标准

- 用户可以创建 `.sdd/tasks/<task-id>/task.md`
- 用户可以启动固定 SDD 工作流
- 每个节点可以读取绑定文档、Skill 和 RAG
- 每个节点执行前生成 `constraint-pack.json`
- 每个节点输出后生成 `gate-result.json`
- 实现 Agent 可以修改文件或生成补丁
- 审查/测试失败后可以回到实现节点
- 文档 Agent 可以生成 `execution-report.md`
- SDD 运行控制台可以展示状态、日志、Git diff、测试输出和报告
