# SDD-Agent-Harness 架构图

## 总体架构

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
  A[VS Code Extension] --> B[运行控制台]
  A --> C[工作流运行时]
  C --> D[WorkflowOrchestrator]
  C --> E[DependencyResolver]
  C --> F[ModelRouter]
  C --> G[AgentExecutor]
  C --> H[HarnessRunner]
  H --> I[CheckRegistry]
  H --> J[EvidenceStore]
  H --> K[GateEngine]
  C --> L[LocalExecutor]
  L --> M[工作区]
  L --> N[Git]
  L --> O[终端]
  C --> P[.sdd 产物]
  C --> Q[知识库]
  F --> R[模型 API]

  classDef ide fill:#dbeafe,stroke:#2563eb,color:#172033
  classDef runtime fill:#dcfce7,stroke:#16a34a,color:#172033
  classDef harness fill:#e0f2fe,stroke:#0284c7,color:#172033
  classDef exec fill:#fef3c7,stroke:#d97706,color:#172033
  classDef data fill:#ede9fe,stroke:#7c3aed,color:#172033
  classDef external fill:#fce7f3,stroke:#db2777,color:#172033

  class A,B ide
  class C,D,E,F,G runtime
  class H,I,J,K harness
  class L,M,N,O exec
  class P,Q data
  class R external
```

## 默认 Pipeline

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
  A[Spec 节点] --> B[Plan 节点]
  B --> C[Build 节点]
  C --> D[Verify 节点]
  D -->|passed| E[Report 节点]
  D -->|rollback-to-build| C

  classDef spec fill:#dbeafe,stroke:#2563eb,color:#172033
  classDef plan fill:#dcfce7,stroke:#16a34a,color:#172033
  classDef build fill:#fef3c7,stroke:#d97706,color:#172033
  classDef verify fill:#ede9fe,stroke:#7c3aed,color:#172033
  classDef report fill:#fce7f3,stroke:#db2777,color:#172033

  class A spec
  class B plan
  class C build
  class D verify
  class E report
```

## 节点执行生命周期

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
  A[解析依赖] --> B[构建上下文]
  B --> C[选择模型]
  C --> D[运行 Agent]
  D --> E[写入产物]
  E --> F[运行检查和限制]
  F --> G[采集证据]
  G --> H[Gate 决策]
  H --> I{路由}
  I -->|passed| J[下一节点]
  I -->|retry-current| B
  I -->|rollback-to-build| K[Build 节点]
  I -->|wait-for-user| L[用户确认]

  classDef deps fill:#dbeafe,stroke:#2563eb,color:#172033
  classDef model fill:#dcfce7,stroke:#16a34a,color:#172033
  classDef agent fill:#fef3c7,stroke:#d97706,color:#172033
  classDef harness fill:#e0f2fe,stroke:#0284c7,color:#172033
  classDef gate fill:#ede9fe,stroke:#7c3aed,color:#172033

  class A,B deps
  class C model
  class D,E agent
  class F,G harness
  class H,I,J,K,L gate
```

## 节点依赖与上下文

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
  A[Spec 文档] --> E[DependencyResolver]
  B[Skill] --> E
  C[知识库] --> E
  D[工作区事实] --> E
  E --> F[ContextBuilder]
  F --> G[ContextPack]
  G --> H[AgentExecutor]
  H --> I[产物]

  classDef source fill:#dbeafe,stroke:#2563eb,color:#172033
  classDef runtime fill:#dcfce7,stroke:#16a34a,color:#172033
  classDef agent fill:#fef3c7,stroke:#d97706,color:#172033

  class A,B,C,D source
  class E,F,G runtime
  class H,I agent
```

## 检测与门禁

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
  A[产物] --> B[CheckRegistry]
  C[工作区事实] --> B
  D[命令] --> B
  E[策略限制] --> B
  B --> F[检查结果]
  F --> G[EvidenceStore]
  F --> H[GateEngine]
  G --> H
  H --> I{决策}
  I -->|passed| J[下一节点]
  I -->|retry-current| K[重试当前节点]
  I -->|rollback-to-build| L[Build 节点]
  I -->|wait-for-user| M[用户确认]

  classDef input fill:#dbeafe,stroke:#2563eb,color:#172033
  classDef check fill:#e0f2fe,stroke:#0284c7,color:#172033
  classDef gate fill:#ede9fe,stroke:#7c3aed,color:#172033

  class A,C,D,E input
  class B,F,G check
  class H,I,J,K,L,M gate
```
