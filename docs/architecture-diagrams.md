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
  A[VS Code Extension] --> B[Run Console]
  A --> C[Workflow Runtime]
  C --> D[WorkflowOrchestrator]
  C --> E[DependencyResolver]
  C --> F[ModelRouter]
  C --> G[AgentExecutor]
  C --> H[HarnessRunner]
  H --> I[CheckRegistry]
  H --> J[EvidenceStore]
  H --> K[GateEngine]
  C --> L[LocalExecutor]
  L --> M[Workspace]
  L --> N[Git]
  L --> O[Terminal]
  C --> P[.sdd Artifacts]
  C --> Q[Knowledge Base]
  F --> R[Model API]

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
  A[Spec] --> B[Plan]
  B --> C[Build]
  C --> D[Verify]
  D -->|passed| E[Report]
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
  A[Resolve Dependencies] --> B[Build Context]
  B --> C[Select Model]
  C --> D[Run Agent]
  D --> E[Write Artifacts]
  E --> F[Run Checks and Limits]
  F --> G[Collect Evidence]
  G --> H[Gate Decision]
  H --> I{Route}
  I -->|passed| J[Next Stage]
  I -->|retry-current| B
  I -->|rollback-to-build| K[Build Stage]
  I -->|wait-for-user| L[User Confirmation]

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
  A[Spec Documents] --> E[DependencyResolver]
  B[Skills] --> E
  C[Knowledge Base] --> E
  D[Workspace Facts] --> E
  E --> F[ContextBuilder]
  F --> G[ContextPack]
  G --> H[AgentExecutor]
  H --> I[Artifacts]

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
  A[Artifacts] --> B[CheckRegistry]
  C[Workspace Facts] --> B
  D[Commands] --> B
  E[Policy Limits] --> B
  B --> F[Check Results]
  F --> G[EvidenceStore]
  F --> H[GateEngine]
  G --> H
  H --> I{Decision}
  I -->|passed| J[Next Stage]
  I -->|retry-current| K[Retry Stage]
  I -->|rollback-to-build| L[Build Stage]
  I -->|wait-for-user| M[User Confirmation]

  classDef input fill:#dbeafe,stroke:#2563eb,color:#172033
  classDef check fill:#e0f2fe,stroke:#0284c7,color:#172033
  classDef gate fill:#ede9fe,stroke:#7c3aed,color:#172033

  class A,C,D,E input
  class B,F,G check
  class H,I,J,K,L,M gate
```
