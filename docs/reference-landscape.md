# Open Source Reference Landscape

这份文档用于指导 SDD-Agent-Harness 的设计优化。核心关键词保持为：

```text
固定工作流 / SDD / Harness
```

设计目标是把成熟开源项目、公开工程方法和可复用 skill 吸收到五节点流程里，让每个节点都有稳定输入、稳定产物、质量门和可审计证据。

## 使用方式

| 类型 | 在本项目中的用法 |
|---|---|
| 直接使用 | 采用其标准格式、CLI、报告文件或库能力 |
| 设计吸收 | 借鉴其流程、边界、artifact 结构或质量门 |
| Adapter 候选 | 包装成 Agent Adapter、Node Skill 或验证插件 |

优先级定义：

| 优先级 | 含义 |
|---|---|
| P0 | MVP 必须落地，支撑固定工作流闭环 |
| P1 | 质量明显提升，适合进入第一个可用版本 |
| P2 | 稳定性、审计、安全和规模化增强 |
| P3 | 生态扩展和高级场景 |

## 设计原则

| 原则 | 落地方式 |
|---|---|
| 固定工作流优先 | 产品层固定 `Spec -> Plan -> Build -> Verify -> Report` |
| Artifact 是事实源 | 节点间通过文件、JSON、日志和 evidence refs 传递事实 |
| Gate 驱动推进 | 每个节点输出 GateDecision，决定继续、等待、重试、回退或完成 |
| 证据先于结论 | Report 中的完成声明必须引用测试、扫描、diff、日志或审查证据 |
| 小批量变更 | Build 按 task id 和 execution wave 生成小 patch |
| 机器可读优先 | Gate、traceability、test summary、scan results 使用 JSON/SARIF/JUnit 等格式 |
| 人审接口清晰 | 写文件、运行命令、安装依赖、删除文件、Git 操作、网络访问进入权限计划 |

## 固定工作流与 SDD 参考

| 项目/方法 | 可吸收能力 | 对应节点 | 用法 | 优先级 |
|---|---|---|---|---|
| GitHub Spec Kit | `spec.md`、`plan.md`、`tasks.md` 的阶段化规格流程 | Spec, Plan | 设计吸收 | P0 |
| OpenSpec | change proposal、spec validation、需求变更管理 | Spec, Plan, Report | 设计吸收 | P0 |
| Kiro Specs | requirements/design/tasks 的 IDE 内规格流 | Spec, Plan | 设计吸收 | P1 |
| ADR | 架构决策记录和决策追溯 | Plan, Report | 直接使用文档格式 | P1 |
| C4 Model | 系统上下文、容器、组件、代码层视图 | Plan, Report | 直接使用图谱结构 | P1 |
| Shape Up | shaping、scope、appetite、risk shaping | Plan | 设计吸收 | P2 |
| LangChain Plan-and-Execute | planner/executor 分离 | Plan, Build | 设计吸收 | P2 |
| Superpowers | plan execution、skill 化工作流提示 | Plan, Build, Verify | Skill 候选 | P2 |

### 吸收结果

Spec Node 负责形成稳定需求事实，Plan Node 负责把需求转成可执行合同。`spec.md` 中的 requirement id、`tasks.md` 中的 task id、`verification-plan.md` 中的 check id 构成主追踪链。

```text
REQ -> TASK -> FILE -> CHECK -> EVIDENCE -> OUTCOME
```

## Agent 执行与 Build 参考

| 项目/方法 | 可吸收能力 | 对应节点 | 用法 | 优先级 |
|---|---|---|---|---|
| SWE-agent ACI | Agent-Computer Interface、命令与文件操作边界 | Build | 设计吸收 | P0 |
| OpenHands | sandbox、runtime、event stream、agent workspace | Build, Verify | 设计吸收/Adapter 候选 | P1 |
| aider | repo map、architect mode、lint/test/commit 工作流 | Plan, Build, Verify | Adapter 候选 | P1 |
| Cline Plan/Act | plan 模式、act 模式、用户批准流 | Plan, Build | 设计吸收 | P1 |
| Continue.dev | 本地上下文索引、IDE 内 Agent 交互 | Spec, Plan, Build | Adapter 候选 | P2 |
| Codex CLI | 本地 Agent 执行、审批和 patch 工作方式 | Build, Verify | Adapter 候选 | P1 |
| Claude Code / CC | plan mode、tool use、subagent/skill 风格执行 | Plan, Build, Verify | Adapter 候选 | P1 |
| Google Small CLs | 小变更、可审查 diff、快速反馈 | Build, Verify | 设计吸收 | P0 |

### 吸收结果

Build Node 采用受控编辑循环：

```text
scan -> patch plan -> edit preview -> approval -> apply -> check -> repair -> summarize
```

核心约束：

| 约束 | 产物 |
|---|---|
| 先读真实仓库事实 | `workspace-scan.md` |
| 先声明修改意图 | `patch-plan.md` |
| 写入前生成预览 | `edit-preview.json` |
| 修改后记录 diff | `patch.diff` |
| 检查命令保存原始输出 | `build-checks.log` |
| 修复循环保留证据 | `repair-log.md` |

## Workflow Runtime 参考

| 项目/方法 | 可吸收能力 | 对应节点 | 用法 | 优先级 |
|---|---|---|---|---|
| LangGraph | state graph、checkpoint、human-in-the-loop、持久化 | 全节点 | Runtime 设计吸收 | P1 |
| AutoGen | 多 Agent 对话、tool routing、group chat | Adapter 层 | Adapter 候选 | P3 |
| CrewAI | role/task/process 编排 | Adapter 层 | Adapter 候选 | P3 |
| Dify | workflow DSL、节点执行、可视化流程 | UI, Runtime | UI/Runtime 设计吸收 | P2 |
| Temporal | durable workflow、retry、activity history | Runtime | Runtime 设计吸收 | P2 |
| Prefect | task run、state、retry、observability | Runtime | Runtime 设计吸收 | P3 |

### 吸收结果

产品层保持固定五节点，运行层吸收状态机、checkpoint、event stream、retry policy 和 human gate。这样可以让用户看到每个节点的状态，也让系统在失败后从最近 artifact 恢复。

## Harness 与 Policy 参考

| 项目/标准 | 可吸收能力 | 对应节点 | 用法 | 优先级 |
|---|---|---|---|---|
| JSON Schema | artifact contract、GateDecision contract、traceability contract | 全节点 | 直接使用 | P0 |
| Pydantic | Python runtime artifact model validation | Runtime | 直接使用 | P0 |
| Zod | UI/TypeScript artifact model validation | UI | 直接使用 | P1 |
| Open Policy Agent | permission policy、command/file/network policy | Build, Verify | 直接使用/设计吸收 | P2 |
| OpenTelemetry | traces、spans、events、运行可观测性 | Runtime, Report | 直接使用 | P2 |
| in-toto | supply chain link metadata | Report | 设计吸收 | P2 |
| SLSA Provenance | run provenance、builder/source/materials | Report | 设计吸收 | P2 |
| CycloneDX | SBOM、dependency evidence | Report | 直接使用格式 | P2 |
| SPDX | license/SBOM 元数据 | Report | 直接使用格式 | P2 |

### 吸收结果

Harness 层需要四类稳定模型：

| 模型 | 作用 |
|---|---|
| `ArtifactRef` | 描述 artifact 路径、类型、hash、来源节点 |
| `EvidenceRef` | 描述日志、测试、扫描、截图、trace、diff 的引用 |
| `GateDecision` | 描述节点结果、路由、原因、证据和回退目标 |
| `PermissionDecision` | 描述用户批准、系统策略、命令/文件/网络范围 |

## Verify 参考

| 项目/标准 | 可吸收能力 | 对应节点 | 用法 | 优先级 |
|---|---|---|---|---|
| SWE-bench Harness | patch apply、test execution、instance result | Verify | 设计吸收 | P1 |
| GitHub Actions | checks、logs、matrix、artifact upload | Verify | 设计吸收 | P1 |
| pytest | 测试执行、JUnit XML、fixture 体系 | Verify | 直接使用 | P0 |
| JUnit XML | 通用测试结果交换格式 | Verify, Report | 直接使用格式 | P0 |
| Playwright Trace Viewer | UI 测试 trace、截图、视频、网络证据 | Verify | 直接使用 | P1 |
| Semgrep | 静态安全扫描、SARIF 输出 | Verify | 直接使用 | P1 |
| CodeQL | 代码安全查询和 code scanning | Verify | 直接使用/集成候选 | P2 |
| reviewdog | 把 lint/test/review 输出转成 annotation | Verify | 直接使用 | P1 |
| Hypothesis | property-based testing | Verify | 直接使用/测试增强 | P2 |
| Stryker | mutation testing、测试强度评估 | Verify | 直接使用/测试增强 | P2 |
| Pact | contract testing、consumer/provider contract | Verify | 直接使用/测试增强 | P2 |
| Allure Report | 测试报告、步骤、附件和趋势 | Report | 直接使用 | P2 |
| ReportPortal | 自动化测试结果聚合和分析 | Report | 直接使用/集成候选 | P3 |
| SARIF | 静态分析结果交换格式 | Verify, Report | 直接使用格式 | P1 |
| Cobertura/Coverage XML | 覆盖率交换格式 | Verify, Report | 直接使用格式 | P1 |

### 吸收结果

Verify Node 的质量判断由四层证据组成：

| 层级 | 证据 |
|---|---|
| Patch integrity | `patch-integrity.json` |
| Tests | `test-output.log`、`junit.xml`、`test-summary.json` |
| Static/Security | `static-checks.log`、`semgrep.sarif`、`codeql.sarif` |
| Review/Strength | `review-findings.md`、`coverage-summary.json`、`mutation-report.json` |

## Report 与 Traceability 参考

| 项目/标准 | 可吸收能力 | 对应节点 | 用法 | 优先级 |
|---|---|---|---|---|
| OpenFastTrace | requirement traceability、coverage analysis | Report | 设计吸收/集成候选 | P1 |
| Allure Report | 人读测试报告、附件、步骤和历史 | Report | 直接使用/集成候选 | P2 |
| ReportPortal | 运行结果聚合、失败分析、趋势 | Report | 集成候选 | P3 |
| SARIF | review finding、security finding、static finding | Verify, Report | 直接使用格式 | P1 |
| JUnit XML | test case、failure、skipped、duration | Verify, Report | 直接使用格式 | P0 |
| Coverage XML | line/branch coverage summary | Verify, Report | 直接使用格式 | P1 |
| SLSA Provenance | run provenance 和材料链路 | Report | 设计吸收 | P2 |
| in-toto | link metadata、layout、supply chain steps | Report | 设计吸收 | P2 |
| CycloneDX/SPDX | SBOM 和 license evidence | Report | 直接使用格式 | P2 |

### 吸收结果

Report Node 输出两份核心文件：

| 文件 | 作用 |
|---|---|
| `execution-report.md` | 面向用户说明完成范围、验证结果、权限记录、风险和后续项 |
| `traceability.json` | 面向机器保存 `REQ -> TASK -> FILE -> CHECK -> EVIDENCE -> OUTCOME` |

## Skill 候选

这些开源 skill 可以作为节点能力参考，也可以逐步封装成本项目的 Node Skill。

| Skill | 可吸收能力 | 对应节点 | 优先级 |
|---|---|---|---|
| `github/awesome-copilot:documentation-writer` | 文档结构、用户导向说明、Diataxis 风格 | Spec, Report | P1 |
| `anthropics/skills:webapp-testing` | 浏览器验证、截图、交互检查 | Verify | P1 |
| `wshobson/agents:python-testing-patterns` | Python 测试模式、fixture、mock、覆盖率 | Verify | P1 |
| `wshobson/agents:javascript-testing-patterns` | JS/TS 测试模式、组件测试、mock | Verify | P1 |
| `wshobson/agents:e2e-testing-patterns` | E2E 测试策略和稳定性模式 | Verify | P1 |
| `alinaqi/claude-bootstrap:code-review` | 结构化 code review、风险分级 | Verify | P1 |
| `lgbarn/devops-skills:subagent-driven-development` | 分工执行、开发任务拆解 | Plan, Build | P2 |
| `expo/skills:expo-cicd-workflows` | CI/CD workflow、release checks | Verify, Report | P3 |

## 五节点优化矩阵

| Node | 最重要优化 | 参考来源 | MVP 产物 |
|---|---|---|---|
| Spec | 需求可验收、可追踪、有稳定 id | Spec Kit, OpenSpec, Kiro Specs | `spec.md`, `requirements-checklist.md`, `spec-delta.md` |
| Plan | Build 合同清晰，任务和验证覆盖需求 | Spec Kit, ADR, C4, Shape Up, Superpowers | `plan.md`, `tasks.md`, `task-graph.json`, `verification-plan.md`, `build-handoff.md` |
| Build | 小批变更、写入前预览、写入后检查 | SWE-agent, OpenHands, aider, Cline, Google Small CLs | `workspace-scan.md`, `edit-preview.json`, `patch.diff`, `build-checks.log` |
| Verify | 证据驱动判断质量和可靠性 | SWE-bench, pytest, Playwright, Semgrep, CodeQL, reviewdog | `junit.xml`, `test-summary.json`, `semgrep.sarif`, `verify-report.md` |
| Report | 完成声明可追踪、可审计、可复盘 | OpenFastTrace, SARIF, Allure, SLSA, in-toto, CycloneDX | `execution-report.md`, `traceability.json`, `run-provenance.json`, `final-gate.json` |

## 推荐实现顺序

### P0: 工作流闭环

1. 定义 `ArtifactRef`、`EvidenceRef`、`GateDecision`、`PermissionDecision`、`TraceabilityEdge` 的 JSON Schema。
2. 在 Python runtime 中用 Pydantic 实现同构模型。
3. 为五个节点写入占位 artifact、GateDecision 和 events.jsonl。
4. 为 `spec.md` requirement、`tasks.md` task、`verification-plan.md` check 生成稳定 id。
5. 在 `Report Node` 生成最小 `traceability.json`。

### P1: 质量证据

1. Build Node 生成 `workspace-scan.md`、`edit-preview.json`、`patch.diff`。
2. Verify Node 解析 JUnit XML、SARIF、coverage XML，并生成 `test-summary.json`。
3. UI 任务接入 Playwright screenshot/trace artifact。
4. 引入 reviewdog 风格 annotation schema，生成 `review-annotations.json`。
5. README 和 overview 展示一条从需求到证据的完整链路。

### P2: 稳定性和安全

1. 引入 OPA/Rego policy，覆盖命令、文件、网络、依赖和 Git 操作。
2. 引入 OpenTelemetry traces，记录 node span、command span、adapter span。
3. Report Node 生成 `run-provenance.json`，吸收 SLSA/in-toto 字段。
4. 支持 CycloneDX/SPDX SBOM 摘要。
5. Verify Node 增加 property-based testing 和 mutation testing 插件。

### P3: 生态扩展

1. 把 Codex CLI、Claude Code/CC、aider、OpenHands 封装成 AdapterProfile。
2. 把 documentation、testing、review、CI/CD skills 封装成 Node Skill。
3. 提供 UI 插件位，展示 Allure/ReportPortal/SARIF/Playwright artifact。
4. 引入 workflow runtime 的 checkpoint/retry/restore 能力。

## Artifact Contract 建议

### GateDecision

```json
{
  "node": "verify",
  "status": "passed",
  "route": "report",
  "reason": "All required checks passed",
  "evidenceRefs": ["evidence:test-summary", "evidence:semgrep-sarif"],
  "rollbackTarget": null,
  "createdAt": "2026-06-08T00:00:00Z"
}
```

### EvidenceRef

```json
{
  "id": "evidence:test-summary",
  "kind": "test-summary",
  "path": ".sdd/tasks/TASK-001/test-summary.json",
  "producerNode": "verify",
  "hash": "sha256:...",
  "relatedRequirements": ["FR-001"],
  "relatedTasks": ["T-001"]
}
```

### TraceabilityEdge

```json
{
  "from": "FR-001",
  "to": "T-001",
  "type": "implemented-by",
  "evidenceRefs": ["evidence:patch-diff"]
}
```

## 参考来源

- GitHub Spec Kit: https://github.github.com/spec-kit/
- OpenSpec: https://openspec.pro/
- OpenSpec CLI docs: https://openspec.dev/
- Kiro Specs: https://kiro.dev/docs/specs/
- ADR: https://adr.github.io/
- C4 Model: https://c4model.com/
- Shape Up: https://basecamp.com/shapeup/3.3-chapter-12
- LangChain Plan-and-Execute: https://www.langchain.com/blog/plan-and-execute-agents
- LangGraph: https://github.com/langchain-ai/langgraph
- AutoGen: https://github.com/microsoft/autogen
- CrewAI: https://github.com/crewAIInc/crewAI
- Dify: https://github.com/langgenius/dify
- Temporal: https://github.com/temporalio/temporal
- OpenHands: https://docs.openhands.dev/openhands/usage/sandboxes/overview
- SWE-agent ACI: https://github.com/SWE-agent/SWE-agent/blob/main/docs/background/aci.md
- aider commands: https://aider.chat/docs/usage/commands.html
- Cline Plan/Act: https://docs.cline.bot/features/plan-and-act
- Google Small CLs: https://google.github.io/eng-practices/review/developer/small-cls.html
- JSON Schema: https://json-schema.org/
- Pydantic: https://docs.pydantic.dev/
- Zod: https://zod.dev/
- Open Policy Agent: https://www.openpolicyagent.org/
- OpenTelemetry: https://opentelemetry.io/
- SWE-bench Harness: https://www.swebench.com/SWE-bench/api/harness/
- pytest: https://docs.pytest.org/en/stable/
- Playwright Trace Viewer: https://playwright.dev/docs/trace-viewer-intro
- Semgrep: https://semgrep.dev/docs/
- CodeQL code scanning: https://docs.github.com/en/code-security/code-scanning/introduction-to-code-scanning/about-code-scanning-with-codeql
- reviewdog: https://github.com/reviewdog/reviewdog
- Hypothesis: https://github.com/HypothesisWorks/hypothesis
- Stryker: https://stryker-mutator.io/docs/
- Pact: https://docs.pact.io/
- OpenFastTrace: https://github.com/itsallcode/openfasttrace
- Allure Report: https://allurereport.org/docs/
- ReportPortal: https://reportportal.io/docs/
- SARIF: https://docs.oasis-open.org/sarif/sarif/v2.0/csprd01/sarif-v2.0-csprd01.pdf
- coverage.py XML: https://coverage.readthedocs.io/en/latest/commands/cmd_xml.html
- SLSA Provenance: https://slsa.dev/provenance
- in-toto: https://in-toto.io/docs/specs/
- CycloneDX: https://cyclonedx.org/
- SPDX: https://spdx.dev/about/overview/
- Skills registry: https://skills.sh/
