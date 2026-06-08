# SDD-Agent-Harness Overview

SDD-Agent-Harness 是一个 Codex-like 本地 AI 开发 App。它用固定工作流承载 AI 编程任务，让一次开发从需求、计划、实现、验证到报告都有文档、证据和 Gate 决策。

核心流程：

```text
Spec -> Plan -> Build -> Verify -> Report
```

用户打开一个本地项目，创建一个任务线程，输入目标，然后沿着这五个节点推进。每个节点都会产生固定 artifact，下游节点只基于已经写入的文档和证据继续工作。

## 这个项目解决什么问题

AI 编程 Agent 擅长快速生成代码，但开发过程常见几个风险：

- 需求含糊，Agent 自行补全范围。
- 计划不足，Build 直接进入大范围改动。
- 改动需要权限确认和范围控制。
- 验证需要测试日志、扫描结果和审查证据。
- 最终结果很难追踪到原始需求。

SDD-Agent-Harness 的设计重点是把这些风险变成固定流程里的检查点。每一步都要求产出文件、证据引用和 Gate 路由，让用户能看到任务为什么推进、为什么回退、为什么等待确认。

## 任务和运行数据

每个任务线程有两个核心目录：

```text
.sdd/tasks/<task-id>/  任务文档包
.sdd/runs/<run-id>/    运行证据包
```

`tasks` 保存面向任务的稳定文档，例如 `spec.md`、`plan.md`、`patch.diff`、`verify-report.md`、`execution-report.md`、`traceability.json`。

`runs` 保存一次执行过程中的证据，例如事件流、命令输出、权限决策、Gate 决策、测试日志、扫描结果和审查发现。

## 三个关键词

这个项目可以用三个关键词介绍：

| 关键词 | 含义 |
|---|---|
| 固定工作流 | 每个任务固定经过 `Spec -> Plan -> Build -> Verify -> Report`，每个节点都有明确输入、输出和 Gate |
| SDD | 每个节点沉淀结构化文档，让需求、计划、改动、验证和报告成为可追踪事实 |
| Harness | 每个节点有输入边界、权限控制、证据采集、Gate 路由和回退策略 |

三者的关系：

```text
固定工作流 = 按什么顺序做
SDD = 留下什么文档
Harness = 如何安全、可控、可验证地做
```

Agent Adapter 是固定工作流里的执行后端。不同节点可以选择 Codex、Claude Code/CC、OpenAI API 或自定义 Agent，但产品的主线是固定节点和节点约束。

## 节点总览

| Node | 最重要的事 | 主要优化 |
|---|---|---|
| Spec | 把模糊目标变成可验收需求 | 澄清、上下文扫描、需求检查、稳定 requirement id |
| Plan | 把需求变成 Build 可执行合同 | 任务图、执行批次、验证矩阵、权限计划、handoff |
| Build | 在受控范围内生成真实代码变更 | scan、preview、approval、小批 patch、check、repair |
| Verify | 用证据判断改动是否可靠 | patch integrity、测试、扫描、审查、失败回退 |
| Report | 让整次任务可以复盘和审计 | traceability、evidence audit、provenance、final Gate |

## Spec Node

Spec Node 最重要的是 **把模糊目标变成可验收、可测试、可追踪的需求事实**。它吸收了 Spec Kit、OpenSpec 这类 spec-driven workflow 的思路：先明确需求，再进入计划。

### 为什么重要

AI 编程任务的很多失败来自需求阶段：用户说的是目标，Agent 执行时会补全范围、假设细节、跳过验收标准。Spec Node 的作用是把这些隐含内容显式化，让后续 Plan、Build、Verify、Report 都围绕同一组 requirement id 工作。

### 如何优化

- **保留原始目标**：先写入 `task.md`，保存用户最初说法、任务 id 和摘要。
- **扫描项目上下文**：生成 `context-summary.md`，记录 README、配置、已有 `.sdd` 记录、相关代码和约束。
- **控制澄清轮次**：一次最多提出三个高影响问题，避免需求阶段失控。
- **记录假设和默认值**：生成 `clarifications.md`，把用户回答、默认选择和假设固定下来。
- **生成正式规格**：生成 `spec.md`，包含 intent、background、user scenarios、functional requirements、quality constraints、deferred scope 和 traceability seeds。
- **需求质量检查**：生成 `requirements-checklist.md`，检查清晰度、可验收性、可测试性、范围边界、本地安全和可追踪性。
- **变更视角**：生成 `spec-delta.md`，说明新增、修改、影响到的能力。

### 关键产物

```text
task.md
context-summary.md
clarifications.md
spec.md
requirements-checklist.md
spec-delta.md
```

### Gate 关注点

Spec Gate 关注需求是否清晰、是否可验收、是否可测试、是否有稳定 requirement id。通过后进入 Plan；关键问题缺失时等待用户；artifact 格式异常时重试当前节点。

## Plan Node

Plan Node 最重要的是 **把需求变成 Build 可以直接执行的合同**。它吸收了 Superpowers plan execution、Kiro specs、GitHub Spec Kit、OpenSpec、ADR、C4、Shape Up、Plan-and-Execute 等思路。

### 为什么重要

高质量 Plan 会收束 Build 的修改范围，并让 Verify 能按需求覆盖做判断。Plan Node 把“要做什么”转成“按什么顺序做、改哪些文件、用什么命令验证、哪些操作需要权限”。

### 如何优化

- **接收 Spec 输入**：生成 `plan-inputs.md`，明确本轮 Plan 读取了哪些上游 artifact。
- **项目发现**：生成 `research.md`，记录相关文件、依赖、命令、测试入口、约束和来源。
- **方案选择**：生成 `design-options.md`，列出 1 到 3 个可行实现路径和取舍。
- **架构决策**：在影响架构、接口、数据或依赖时生成 `architecture-map.md`、`decision-records.md`、`data-model.md` 和 `contracts/`。
- **实施计划**：生成 `plan.md`，固定范围、影响文件、命令策略、风险控制和 rollout notes。
- **任务拆解**：生成 `tasks.md` 和 `task-graph.json`，记录 task id、依赖、影响文件、完成条件和 requirement id。
- **执行分批**：生成 `execution-waves.md`，把 Build 拆成安全的小批次。
- **验证矩阵**：生成 `verification-plan.md`，把每个 requirement id 映射到测试、审查、命令或证据。
- **权限计划**：生成 `permission-plan.md`，提前列出源码写入、命令、依赖安装、删除、Git 和网络操作。
- **Build 交接合同**：生成 `build-handoff.md`，让 Build Agent 可以直接执行。
- **Plan Gate**：生成 `plan-gate.json`，检查需求是否都有任务覆盖和验证覆盖。

### 关键产物

```text
plan-inputs.md
research.md
design-options.md
architecture-map.md
decision-records.md
plan.md
tasks.md
task-graph.json
execution-waves.md
verification-plan.md
permission-plan.md
build-handoff.md
plan-gate.json
```

### Gate 关注点

Plan Gate 关注每个 requirement 是否有 task 覆盖和 verification 覆盖，Build 是否拿到明确 handoff，权限和风险是否提前列出。通过后进入 Build；任务或验证映射需要补齐时重试 Plan；需求本身有问题时回到 Spec。

## Build Node

Build Node 最重要的是 **在受控范围内产生真实、可验证、可回退的代码变更**。它吸收了 SWE-agent ACI、OpenHands sandbox、Codex approvals、Cline Plan/Act、aider lint/test、Google Small CL、CodeQL/Semgrep 等方案的核心思想。

核心循环：

```text
scan -> patch plan -> preview -> approve -> apply -> check -> repair -> summarize
```

### 为什么重要

Build 是唯一直接修改源码的节点。质量风险、权限风险和幻觉风险都集中在这里。Build Node 的设计重点是把 Agent 的编辑行为放进受控工具链：先扫描事实，再预览改动，再审批，再写入，再检查。

### 如何优化

- **读取 handoff**：生成 `build-inputs.md`，确认 Build 只使用 Plan 交接的任务、权限、验证和执行 wave。
- **先扫描再编辑**：生成 `workspace-scan.md`，用真实仓库事实确认文件、符号、依赖、命令和测试入口。
- **小批 patch**：生成 `patch-plan.md`，按 task id 和 requirement id 分批处理。
- **编辑预览**：生成 `edit-preview.json`，在改文件前列出路径、操作、原因、风险、task id、requirement id 和审批状态。
- **权限确认**：源码写入、命令执行、依赖安装、删除、Git 操作和网络访问按策略进入审批。
- **受控写入**：应用变更后生成 `patch.diff`，所有 changed file 都要映射到 task id 和 requirement id。
- **本地检查**：生成 `build-checks.log`，保存 format、lint、typecheck、unit test 或配置命令输出。
- **安全和静态扫描**：配置存在时生成 `security-checks.log` 或 `diff-scan.log`。
- **失败修复记录**：检查失败时生成 `repair-log.md`，记录失败证据、修复尝试和剩余问题。
- **Build 总结**：生成 `build-summary.md`，汇总 changed files、覆盖情况、命令结果、证据和风险。

### 关键产物

```text
build-inputs.md
workspace-scan.md
patch-plan.md
edit-preview.json
patch.diff
build-checks.log
security-checks.log
diff-scan.log
repair-log.md
build-summary.md
```

### Gate 关注点

Build Gate 关注 patch 是否真实生成，changed file 是否在批准范围内，检查是否通过，证据是否齐全。通过后进入 Verify；需要写文件或运行高风险命令时等待用户；handoff 或文件映射无效时回到 Plan。

## Verify Node

Verify Node 最重要的是 **用证据判断 Build 的改动是否满足需求并且足够可靠**。它吸收了 SWE-bench Harness、GitHub Actions、pytest/JUnit XML、Playwright trace、Semgrep、CodeQL、reviewdog、Hypothesis、Stryker mutation testing 和 Google Engineering Practices 的质量门思路。

### 为什么重要

AI Agent 常见问题是把“代码已改”当作“任务已完成”。Verify Node 把完成标准从主观声明改成证据判断：测试输出、机器可读结果、静态扫描、安全扫描、UI trace、审查注释和 requirement 覆盖。

### 如何优化

- **接收验证输入**：生成 `verify-inputs.md`，记录 Spec、Plan、Build、patch 和检查配置。
- **Patch 完整性检查**：生成 `patch-integrity.json`，确认 changed files 在批准范围内，并且映射 task id 和 requirement id。
- **测试执行**：生成 `test-output.log`、`junit.xml` 和 `test-summary.json`，保存 raw output 和机器可读结果。
- **静态检查**：生成 `static-checks.log`，保存 lint、typecheck 或项目静态分析输出。
- **安全扫描**：配置存在时生成 `semgrep.sarif`、`codeql.sarif` 或 `security-findings.json`。
- **UI 证据**：UI 任务保存 Playwright 或等价报告、截图、trace、视频等 artifact。
- **测试强度检查**：配置存在时生成 `coverage-summary.json`、`property-test-output.log` 或 `mutation-report.json`。
- **审查结果结构化**：生成 `review-findings.md` 和 `review-annotations.json`，包含文件、行号、严重级别、requirement id 和 evidence refs。
- **Verify Gate**：生成 `verify-report.md` 和 `verify-gate.json`，决定进入 Report、回退 Build、重试 Verify 或回退 Plan。

### 关键产物

```text
verify-inputs.md
patch-integrity.json
test-output.log
junit.xml
test-summary.json
static-checks.log
semgrep.sarif
codeql.sarif
security-findings.json
coverage-summary.json
property-test-output.log
mutation-report.json
review-findings.md
review-annotations.json
verify-report.md
verify-gate.json
```

### Gate 关注点

Verify Gate 关注 required checks 是否通过，每个 requirement 是否有 check 或 accepted skip policy，失败项是否能定位到 requirement 和 evidence。通过后进入 Report；实现或测试失败时回到 Build；验证矩阵无效时回到 Plan。

## Report Node

Report Node 最重要的是 **把整次任务变成可以复盘、审计和机器读取的最终记录**。它吸收了 OpenFastTrace、Allure Report、ReportPortal、SARIF、JUnit/Coverage XML、SLSA provenance、in-toto、CycloneDX 和 SPDX 的设计思路。

### 为什么重要

一个 AI 开发任务结束后，用户需要知道完成了什么、证据在哪里、还有哪些风险。Report Node 把前面四个节点的文档和证据收束为一个人读报告和一个机读追踪图。

### 如何优化

- **接收全链路输入**：生成 `report-inputs.md`，列出 Spec、Plan、Build、Verify、Gate、Evidence 和 skipped artifacts。
- **追踪关系草稿**：生成 `traceability-draft.json`，串起 user goal、requirement、task、changed file、check、evidence、Gate 和 outcome。
- **证据审计**：生成 `evidence-audit.json`，检查 completed claims、missing evidence、skipped checks、failed checks 和 residual risks。
- **运行来源记录**：生成 `run-provenance.json`，记录 task id、run id、输入输出 artifact、hash、命令、adapter、model、permission 和 Gate。
- **供应链摘要**：可用时生成 `sbom-summary.json`，汇总 SBOM、license、dependency risk 或 scanner refs。
- **人读报告**：生成 `execution-report.md`，说明结果、范围、changed files、验证、权限、Gate 历史、风险和 follow-up items。
- **机读追踪**：生成 `traceability.json`，保存最终 requirement、task、file、check、evidence、Gate 和 outcome 映射。
- **Final Gate**：生成 `final-gate.json`，确认 report、traceability、evidence audit 和 provenance 是否满足完成条件。

### 关键产物

```text
report-inputs.md
traceability-draft.json
evidence-audit.json
run-provenance.json
sbom-summary.json
execution-report.md
traceability.json
final-gate.json
```

### Gate 关注点

Report Gate 关注每个 completed claim 是否有证据，每个 requirement 是否有 outcome，每个 changed file 是否能追到 task 和 requirement。通过后 run 完成；证据缺失时回到 Verify；patch 追踪缺失时回到 Build；任务映射无效时回到 Plan。

## Gate 路由

每个节点都会产生 Gate 决策。Gate 决策决定工作流继续、等待、重试、回退或停止。

| Route | 含义 |
|---|---|
| `passed` | 当前节点通过，进入下一节点 |
| `wait-for-user` | 等待用户补充信息或批准操作 |
| `retry-current` | 当前节点可以基于现有输入重试 |
| `rollback-to-spec` | 回到 Spec 修正需求 |
| `rollback-to-plan` | 回到 Plan 修正方案、任务或验证矩阵 |
| `rollback-to-build` | 回到 Build 修复实现或测试失败 |
| `stopped` | 权限、策略或严重错误阻止继续 |
| `completed` | Report 节点完成，任务结束 |

## 最终设计效果

SDD-Agent-Harness 的核心设计是把 Agent 放进一个可观察的工程流程：

```text
需求有 id
计划有任务图
改动有 diff 和权限记录
验证有机器可读结果
报告有 traceability
```

这套流程让用户能更稳定地使用 AI 编程 Agent，同时收束范围漂移、幻觉声明、证据缺口和复盘成本。

## 开源参考

设计参考清单见 [reference-landscape.md](reference-landscape.md)。这份清单把 Spec Kit、OpenSpec、SWE-agent、OpenHands、aider、Cline、LangGraph、OPA、OpenTelemetry、SWE-bench、Playwright、Semgrep、OpenFastTrace、Allure、SLSA、in-toto、CycloneDX、SPDX 和可复用 skill 映射到五个节点，用于指导后续 artifact schema、Gate、Evidence、Adapter 和验证插件实现。
