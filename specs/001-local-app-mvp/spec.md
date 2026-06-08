# Feature Specification: Local App MVP

**Feature Branch**: `001-local-app-mvp`

**Created**: 2026-06-02

**Status**: Draft

**Input**: User description: "实现 SDD-Agent-Harness 第一版 MVP：本地桌面 App 作为 Codex、Claude Code/CC、OpenAI API 等 AI 编程 Agent 的外层壳；目标产品支持多个本地项目，第一版支持打开一个本地项目，创建一个 active task thread，输入任务目标，并按固定 Spec -> Plan -> Build -> Verify -> Report 节点执行；每个节点可进入、可操作、可查看 SDD 和 Harness；节点文档写入 .sdd/tasks/<task-id>/，运行证据写入 .sdd/runs/<run-id>/；每个节点可选择不同 Agent Adapter；用户可以查看节点状态、SDD 文档、Diff、命令输出、测试结果、Evidence 和 Gate 路由，并确认高风险本地操作；最终生成 execution-report.md 和 traceability.json。"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Run A Local SDD Task (Priority: P1)

A developer opens one local project in the desktop app, creates one active task thread,
enters a development goal, and starts the fixed Spec -> Plan -> Build -> Verify ->
Report node workflow. The app creates the task document package and run evidence package,
then shows each fixed node as it progresses.
The node list lets the user switch between Spec, Plan, Build, Verify, and Report.

**Why this priority**: This is the core product loop. Without it, the app cannot deliver
SDD-driven local AI development.

**Independent Test**: Can be fully tested by opening a local repository, entering one
task goal, starting the workflow, and verifying that the app creates one task package,
one run package, and visible stage progress.

**Acceptance Scenarios**:

1. **Given** a local repository without an active run, **When** the user creates a task
   thread and starts the workflow, **Then** the app creates `.sdd/tasks/<task-id>/task.md`
   and `.sdd/runs/<run-id>/run.json`.
2. **Given** a running task, **When** the workflow advances stages, **Then** the thread
   fixed node switcher shows Spec, Plan, Build, Verify, and Report nodes in order.
3. **Given** a completed run, **When** the user opens the task package, **Then** the
   expected SDD documents are present for completed stages.

---

### User Story 2 - Review SDD Documents And Evidence (Priority: P2)

A developer reviews generated SDD documents, diffs, command output, test output,
evidence, and Gate decisions inside the app to understand what happened and why.

**Why this priority**: The app's value depends on making AI work inspectable and
traceable.

**Independent Test**: Can be tested with a seeded completed run by opening the run
console and verifying that documents, evidence, and gate routes are visible from the task
thread.

**Acceptance Scenarios**:

1. **Given** a run with generated documents, **When** the user selects a stage, **Then**
   the app displays the stage documents and linked evidence.
2. **Given** a Build stage with changes, **When** the user opens the Diff view, **Then**
   the app displays the saved patch and changed file summary.
3. **Given** a Verify stage with checks, **When** the user opens the Gate details, **Then**
   the app displays check results, failure reasons, evidence links, and next route.

---

### User Story 3 - Confirm High-Risk Local Operations (Priority: P3)

A developer receives a clear confirmation request before the system modifies source
files, runs commands, installs dependencies, performs sensitive Git operations, or uses
external network access.

**Why this priority**: Local safety is required for trust and recoverability.

**Independent Test**: Can be tested by triggering a planned source write or command run
and verifying that the app asks for confirmation and records the user's decision.

**Acceptance Scenarios**:

1. **Given** a stage requests a source file write, **When** the policy requires
   confirmation, **Then** the app shows the operation, reason, affected scope, and
   approve/deny controls.
2. **Given** a user denies an operation, **When** the workflow handles the denial, **Then**
   the run records the permission decision and routes to a wait-for-user or stopped state.
3. **Given** a user approves an operation, **When** the operation completes, **Then** the
   run records the permission decision and links it to the resulting evidence.

---

### User Story 4 - Select Agent Backends Per Stage (Priority: P4)

A developer can see and choose which Agent Adapter profile each stage uses, including
Codex, Claude Code/CC, OpenAI API, or another configured adapter.

**Why this priority**: The product should orchestrate existing agent tools instead of
locking users into one backend.

**Independent Test**: Can be tested by configuring profiles for stages and verifying that
the app displays each selected backend before a run starts.

**Acceptance Scenarios**:

1. **Given** configured Agent Adapter profiles, **When** the user reviews workflow
   settings, **Then** each stage shows its selected adapter and profile.
2. **Given** a missing adapter command or credential, **When** the user starts a run,
   **Then** the app reports the missing backend requirement before that stage executes.

---

### User Story 5 - Operate Each Fixed Node (Priority: P2)

A developer can select any fixed node, read its current interaction state, inspect its
artifacts and evidence, and use node actions such as continue, ask, approve, and
rollback.

**Why this priority**: The product is a Codex-like project app with fixed SDD/Harness
nodes inside each thread. Nodes should be operable work areas.

**Independent Test**: Can be tested by starting a seeded run and verifying the app shows a
left fixed node list, center node interaction panel, and right Artifacts/Evidence/Gate panel.

**Acceptance Scenarios**:

1. **Given** a run has started, **When** the user selects Spec Node, **Then** the app
   displays the Spec interaction panel and Spec artifacts.
2. **Given** the user selects Build Node, **When** Build artifacts exist, **Then** the
   app displays the Build interaction panel, patch diff, evidence, and Gate decision.
3. **Given** a stage requests user input, **When** the user chooses continue, ask,
   approve, or rollback, **Then** the app records the intended stage action.
4. **Given** a Gate decision changes the route, **When** the user views the fixed node
   switcher, **Then** the switcher highlights the current node and shows the next node or
   rollback target.

---

### User Story 6 - Produce A Plan-Ready Spec (Priority: P1)

A developer starts a task and the Spec Node turns the raw goal into a plan-ready feature
specification. The node scans local project context, asks concise clarification questions
when needed, records assumptions, generates a requirements checklist, and prepares
traceability seeds for downstream Plan, Build, Verify, and Report stages.

**Why this priority**: Spec quality determines downstream task scope, implementation
safety, verification accuracy, and final traceability.

**Independent Test**: Can be tested by starting one task with an ambiguous goal and
verifying that the Spec Node creates task, context, clarification, spec, checklist, and
delta artifacts before Plan begins.

**Acceptance Scenarios**:

1. **Given** a raw user goal, **When** the Spec Node starts, **Then** the app creates
   `task.md` with the original goal, task id, and task summary.
2. **Given** project files and `.sdd` context exist, **When** the Spec Node scans context,
   **Then** the app creates `context-summary.md` with relevant project facts and source
   references.
3. **Given** the goal has unclear scope, acceptance criteria, or constraints, **When** the
   Spec Node reaches clarification, **Then** the app records concise questions and user
   answers in `clarifications.md`.
4. **Given** clarification is complete or defaults are accepted, **When** the Spec Node
   specifies the task, **Then** the app creates `spec.md` with intent, background, user
   scenarios, functional requirements, quality constraints, deferred scope, and
   traceability seeds.
5. **Given** `spec.md` exists, **When** readiness checks run, **Then** the app creates
   `requirements-checklist.md` and routes to Plan only when the checklist reaches a
   plan-ready result.
6. **Given** existing project specs or previous `.sdd` task records exist, **When** the
   Spec Node completes, **Then** the app creates `spec-delta.md` describing added,
   changed, and impacted capabilities.

---

### User Story 7 - Produce A Build-Ready Plan (Priority: P1)

A developer reviews the Plan Node after Spec completes and sees a build-ready execution
plan. The node combines project discovery, design alternatives, architecture decisions,
task decomposition, verification mapping, permission planning, and Build Agent handoff
into a coherent plan package.

**Why this priority**: Plan quality determines whether Build can execute focused changes
and whether Verify can test the requirements with clear evidence.

**Independent Test**: Can be tested by completing Spec for one task and verifying that
Plan creates research, design, task graph, verification, permission, and handoff artifacts
that reference stable requirement ids.

**Acceptance Scenarios**:

1. **Given** `spec.md`, `requirements-checklist.md`, `clarifications.md`, and
   `spec-delta.md` exist, **When** the Plan Node starts, **Then** the app creates
   `plan-inputs.md` summarizing the accepted Spec inputs and readiness result.
2. **Given** a local project is selected, **When** the Plan Node performs discovery,
   **Then** the app creates `research.md` with relevant files, dependencies, commands,
   tests, constraints, and source references.
3. **Given** more than one viable implementation path exists, **When** the Plan Node
   evaluates options, **Then** the app creates `design-options.md` with 1-3 options,
   tradeoffs, risks, and a selected approach.
4. **Given** the selected approach changes architecture, interfaces, contracts, or data,
   **When** the Plan Node finalizes design, **Then** the app creates `architecture-map.md`,
   `decision-records.md`, `data-model.md`, and `contracts/` as applicable.
5. **Given** a selected approach exists, **When** the Plan Node writes the implementation
   plan, **Then** the app creates `plan.md` with scope, affected files, command strategy,
   risk controls, and rollout notes.
6. **Given** `plan.md` exists, **When** the Plan Node decomposes work, **Then** the app
   creates `tasks.md`, `task-graph.json`, and `execution-waves.md` with task ids,
   dependencies, parallelization opportunities, and completion checks.
7. **Given** stable requirement ids exist in `spec.md`, **When** the Plan Node prepares
   verification, **Then** the app creates `verification-plan.md` mapping each requirement
   to tests, reviews, commands, and expected evidence.
8. **Given** Build may write files or run commands, **When** the Plan Node prepares
   execution, **Then** the app creates `permission-plan.md` and `build-handoff.md` with
   allowed scope, commands, stop conditions, and Build Agent instructions.
9. **Given** all Plan artifacts are valid, **When** the Plan Gate runs, **Then** the app
   creates `plan-gate.json` and routes to Build when each requirement maps to tasks and
   verification checks.

---

### User Story 8 - Execute A Controlled Build Loop (Priority: P1)

A developer enters the Build Node and sees a controlled implementation loop based on the
accepted Plan handoff. The node scans the workspace, creates small patch batches, previews
edits, requests required approvals, applies changes, runs local checks, repairs failures
within the approved scope, and records evidence for every claim.

**Why this priority**: Build is the stage that changes local source code. A controlled
loop improves implementation quality, keeps changes stable, and grounds Agent output in
repository facts and run evidence.

**Independent Test**: Can be tested by completing Plan for one task and running Build with
a small source change. The test verifies that Build creates scan, preview, patch, check,
security, and summary artifacts with requirement and task references.

**Acceptance Scenarios**:

1. **Given** `build-handoff.md`, `tasks.md`, `task-graph.json`, `execution-waves.md`,
   `verification-plan.md`, and `permission-plan.md` exist, **When** Build starts, **Then**
   the app creates `build-inputs.md` summarizing accepted Build inputs and artifact refs.
2. **Given** Build has accepted inputs, **When** the node scans the workspace, **Then** the
   app creates `workspace-scan.md` with actual file paths, symbols, dependencies,
   commands, tests, and missing facts.
3. **Given** execution waves exist, **When** Build prepares implementation, **Then** the app
   creates `patch-plan.md` that groups edits into small requirement-linked batches.
4. **Given** a patch batch is ready, **When** Build previews edits, **Then** the app creates
   `edit-preview.json` with file paths, edit type, reason, task ids, requirement ids, risk
   level, and required approvals.
5. **Given** an edit requires source writes, command execution, dependency installation,
   deletion, Git operations, or network access, **When** policy requires confirmation,
   **Then** the app records an approval request before executing that operation.
6. **Given** required approvals are recorded, **When** Build applies changes, **Then** the
   app creates `patch.diff` and links every changed file to at least one task id and
   requirement id.
7. **Given** a patch batch is applied, **When** local checks run, **Then** the app creates
   `build-checks.log` with format, lint, typecheck, unit test, or configured command output.
8. **Given** security or static analysis checks are configured, **When** Build completes
   a patch batch, **Then** the app creates `security-checks.log` or `diff-scan.log` with
   findings and evidence refs.
9. **Given** local checks fail within the approved scope, **When** Build attempts repair,
   **Then** the app creates `repair-log.md` with failure evidence, repair attempts, and
   remaining issues.
10. **Given** Build finishes, **When** the Build Gate runs, **Then** the app creates
    `build-summary.md` with changed files, task coverage, requirement coverage, command
    results, evidence refs, risks, and next route.

---

### User Story 9 - Run Evidence-Based Verification (Priority: P1)

A developer enters the Verify Node and sees a requirement-linked quality gate over the
Build output. The node checks patch integrity, executes tests, collects machine-readable
results, runs static and security scans when configured, reviews the diff, measures
coverage or test strength when available, and decides whether to proceed to Report or
return to Build.

**Why this priority**: Verify protects the workflow from incorrect, incomplete, unsafe, or
unsupported implementation claims.

**Independent Test**: Can be tested by running Verify after a sample Build and checking
that patch integrity, test, scan, review, and Gate artifacts reference requirement ids,
task ids, changed files, and evidence paths.

**Acceptance Scenarios**:

1. **Given** `spec.md`, `verification-plan.md`, `patch.diff`, `build-summary.md`, and
   `build-checks.log` exist, **When** Verify starts, **Then** the app creates
   `verify-inputs.md` summarizing accepted verification inputs and artifact refs.
2. **Given** Build produced changed files, **When** Verify checks patch integrity, **Then**
   the app creates `patch-integrity.json` verifying approved scope, task coverage,
   requirement coverage, and changed file mappings.
3. **Given** configured test commands exist, **When** Verify executes tests, **Then** the
   app creates `test-output.log`, `junit.xml` when available, and `test-summary.json` with
   command results, failures, skipped checks, and evidence refs.
4. **Given** static checks are configured, **When** Verify runs lint, typecheck, or project
   static analysis, **Then** the app creates `static-checks.log` with command output and
   structured findings when available.
5. **Given** security scanning is configured, **When** Verify runs Semgrep, CodeQL, or an
   equivalent scanner, **Then** the app creates `semgrep.sarif`, `codeql.sarif`, or
   `security-findings.json` with evidence refs.
6. **Given** the task affects UI behavior, **When** Verify runs UI checks, **Then** the app
   creates Playwright or equivalent artifacts such as `playwright-report/`, screenshots, or
   trace archives when available.
7. **Given** coverage, property-based testing, or mutation testing is configured, **When**
   Verify runs strength checks, **Then** the app creates `coverage-summary.json`,
   `property-test-output.log`, or `mutation-report.json`.
8. **Given** patch, test, and scan evidence exist, **When** Verify performs review, **Then**
   the app creates `review-findings.md` and `review-annotations.json` with file, line,
   severity, requirement id, and evidence references.
9. **Given** all verification checks complete, **When** the Verify Gate runs, **Then** the
   app creates `verify-report.md` and `verify-gate.json` with passed checks, failed checks,
   affected requirements, evidence refs, next route, and rollback target.

---

### User Story 10 - Produce A Traceable Execution Report (Priority: P1)

A developer enters the Report Node and receives a final human-readable report plus a
machine-readable traceability record. The node assembles Spec, Plan, Build, and Verify
artifacts, audits evidence completeness, records provenance, summarizes supply-chain
metadata when available, and closes the run through a final Gate.

**Why this priority**: Report turns the workflow into an auditable development record that
humans can review and tools can query later.

**Independent Test**: Can be tested by completing Verify for one task and checking that
Report creates report input, traceability draft, evidence audit, provenance, optional SBOM
summary, final report, traceability, and final Gate artifacts.

**Acceptance Scenarios**:

1. **Given** Spec, Plan, Build, and Verify artifacts exist, **When** Report starts, **Then**
   the app creates `report-inputs.md` listing accepted upstream artifacts, Gate decisions,
   evidence refs, and skipped optional artifacts.
2. **Given** stable requirement ids exist, **When** Report assembles traceability, **Then**
   the app creates `traceability-draft.json` mapping user goal, requirements, tasks,
   changed files, checks, evidence, Gate decisions, and outcomes.
3. **Given** traceability draft exists, **When** Report audits evidence, **Then** the app
   creates `evidence-audit.json` identifying covered claims, missing evidence, skipped
   checks, failed checks, and final risk entries.
4. **Given** run metadata is available, **When** Report records provenance, **Then** the
   app creates `run-provenance.json` with task id, run id, inputs, artifact hashes when
   available, commands, adapters, models, permissions, and Gate decisions.
5. **Given** dependency or supply-chain metadata is available, **When** Report summarizes
   it, **Then** the app creates `sbom-summary.json` with SBOM, license, or dependency risk
   references.
6. **Given** report inputs and evidence audit are complete, **When** Report writes the final
   human-readable report, **Then** the app creates `execution-report.md` with outcome,
   changed files, verification results, evidence links, permission decisions, Gate history,
   risks, skipped checks, and follow-up items.
7. **Given** traceability draft passes validation, **When** Report writes the final
   machine-readable record, **Then** the app creates `traceability.json` with final
   requirement, task, file, check, evidence, and outcome mappings.
8. **Given** final artifacts exist, **When** the Report Gate runs, **Then** the app creates
   `final-gate.json` and marks the run completed when traceability and evidence checks pass.

### Edge Cases

- The selected project lacks a `.sdd/config.yaml`; the app guides the user to initialize
  or create the required config before running.
- A task thread is already active; the app blocks starting another active run and shows the
  current run.
- A stage artifact is missing or malformed; the next stage stops and reports the missing
  artifact path.
- A configured Agent Adapter is unavailable; the app reports the unavailable adapter and
  lets the user choose a valid profile.
- A command fails during Verify; the Gate route records failure evidence and returns to
  Build when configured.
- A user denies a high-risk operation; the workflow records the denial and stops or waits
  according to policy.
- The Spec Node cannot find meaningful project context; the app records an empty or
  limited context scan and continues with explicit assumptions.
- The Spec Node has unanswered critical clarification questions; the Gate route enters
  wait-for-user and keeps Plan blocked until the answers or defaults are recorded.
- The Plan Node finds conflicting project facts; the app records the conflict in
  `research.md` and routes to wait-for-user or retry-current based on impact.
- The Plan Node cannot map a requirement to a task or verification check; the Plan Gate
  records the missing mapping and routes to retry-current.
- The Plan Node discovers that the accepted Spec scope is too broad for one safe Build
  pass; the app records execution waves and asks for user confirmation before Build.
- The Build Node finds that a handoff file path or symbol does not exist; the app records
  the missing fact in `workspace-scan.md` and routes to retry-current or rollback-to-plan.
- The Build Node generates an edit outside approved scope; the app blocks the edit,
  records the blocked preview, and routes to wait-for-user or rollback-to-plan.
- The Build Node local checks fail after repair attempts; the Gate records failed checks
  and routes to retry-current or rollback-to-plan based on whether the plan is still valid.
- The Build Node detects a dirty workspace before applying changes; the app records the
  changed files and asks for user confirmation before writing source files.
- The Verify Node receives a patch with changed files outside the approved scope; the Gate
  records the integrity failure and routes to rollback-to-build or rollback-to-plan.
- The Verify Node cannot run a configured test command; the app records the missing
  command and routes to wait-for-user or rollback-to-plan based on command ownership.
- The Verify Node finds failing tests or blocking review findings; the Gate records
  affected requirements and routes to rollback-to-build.
- The Verify Node cannot produce optional scan artifacts because the scanner is
  unavailable; the app records skipped checks and applies configured severity policy.
- The Report Node finds a completed requirement without evidence; the app records the
  missing evidence in `evidence-audit.json` and routes to retry-current or rollback-to-verify.
- The Report Node finds a changed file without task or requirement mapping; the app records
  the traceability gap and routes to rollback-to-build or rollback-to-plan.
- The Report Node cannot create optional SBOM or provenance metadata; the app records the
  skipped artifact and applies configured severity policy.
- The Report Node receives a failed Verify Gate; the app preserves the partial report and
  routes according to the Verify rollback target.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The app MUST allow the user to select exactly one local repository as the
  active project for the MVP.
- **FR-002**: The app MUST allow the user to create one active task thread for the active
  project.
- **FR-003**: The app MUST prevent more than one active task thread from running at the
  same time.
- **FR-004**: The app MUST create a task document package at `.sdd/tasks/<task-id>/` when
  a task thread starts.
- **FR-005**: The app MUST create a run evidence package at `.sdd/runs/<run-id>/` when a
  workflow run starts.
- **FR-006**: The app MUST execute stages in the fixed order: Spec, Plan, Build, Verify,
  Report.
- **FR-007**: The Spec stage MUST generate `task.md`, `context-summary.md`,
  `clarifications.md`, `spec.md`, `requirements-checklist.md`, and `spec-delta.md`.
- **FR-008**: The Plan stage MUST generate `plan-inputs.md`, `research.md`,
  `design-options.md`, `architecture-map.md`, `decision-records.md`, `plan.md`,
  `data-model.md`, `contracts/`, `quickstart.md`, `tasks.md`, `task-graph.json`,
  `execution-waves.md`, `verification-plan.md`, `permission-plan.md`,
  `build-handoff.md`, and `plan-gate.json`.
- **FR-009**: The Plan stage MUST generate `tasks.md` before Build begins.
- **FR-010**: The Build stage MUST generate `build-inputs.md`, `workspace-scan.md`,
  `patch-plan.md`, `edit-preview.json`, `patch.diff`, `build-checks.log`,
  `security-checks.log` or `diff-scan.log` when configured, `repair-log.md` when repair
  is attempted, and `build-summary.md`.
- **FR-011**: The Verify stage MUST generate `verify-inputs.md`,
  `patch-integrity.json`, `test-output.log`, `junit.xml` when available,
  `test-summary.json`, `static-checks.log`, `semgrep.sarif`, `codeql.sarif`, or
  `security-findings.json` when configured, UI trace artifacts when configured,
  `coverage-summary.json`, `property-test-output.log`, or `mutation-report.json` when
  configured, `review-findings.md`, `review-annotations.json`, `verify-report.md`, and
  `verify-gate.json`.
- **FR-012**: The Report stage MUST generate `report-inputs.md`,
  `traceability-draft.json`, `evidence-audit.json`, `run-provenance.json`,
  `sbom-summary.json` when metadata is available, `execution-report.md`,
  `traceability.json`, and `final-gate.json`.
- **FR-013**: The app MUST display stage status, current stage, generated documents, and
  next route for the active task thread.
- **FR-014**: The app MUST display saved Diff, command output, test output, evidence, and
  Gate decisions for each completed relevant stage.
- **FR-015**: The app MUST support configured Agent Adapter profiles for Codex, Claude
  Code/CC, OpenAI API, and custom adapters.
- **FR-016**: The app MUST display the selected Agent Adapter profile for each stage before
  the stage executes.
- **FR-017**: The app MUST detect unavailable required Agent Adapter profiles before the
  affected stage executes.
- **FR-018**: The app MUST request user confirmation for source writes when policy requires
  confirmation.
- **FR-019**: The app MUST request user confirmation for command execution when policy
  requires confirmation.
- **FR-020**: The app MUST request user confirmation for dependency installation, deletion,
  Git history operations, and external network operations.
- **FR-021**: The app MUST record permission decisions under the run evidence package.
- **FR-022**: The app MUST record traceability from task input to spec, plan, artifacts,
  evidence, Gate decisions, and report entries.
- **FR-023**: The app MUST expose failure reasons and next route decisions for failed
  checks, denied permissions, unavailable adapters, and malformed artifacts.
- **FR-024**: The app MUST route Verify failures back to Build when the Gate decision is
  rollback-to-build.
- **FR-025**: The app MUST keep `.sdd/tasks/<task-id>/` and `.sdd/runs/<run-id>/` as the
  source of truth for the fixed node workspace.
- **FR-026**: The app MUST present Spec, Plan, Build, Verify, and Report as fixed
  operable nodes inside a task thread.
- **FR-027**: The app MUST display the selected node interaction area and linked
  Artifacts/Evidence/Gate panel.
- **FR-028**: The app MUST expose stage actions for continue, ask, approve, and rollback.
- **FR-029**: The app MUST provide a persistent fixed node switcher that visibly
  communicates node order, current node, node status, Gate route, and rollback target.
- **FR-030**: The Spec stage MUST preserve the raw user goal in `task.md` before any
  rewritten or summarized requirement is generated.
- **FR-031**: The Spec stage MUST scan local project context and existing `.sdd` records
  into `context-summary.md` with source references for the facts it uses.
- **FR-032**: The Spec stage MUST ask at most three high-impact clarification questions in
  one interaction round unless the user explicitly requests deeper discovery.
- **FR-033**: The Spec stage MUST record clarification answers, accepted defaults, and
  explicit assumptions in `clarifications.md`.
- **FR-034**: The Spec stage MUST structure `spec.md` with intent, background, user
  scenarios, functional requirements, quality constraints, deferred scope, acceptance
  checklist, and traceability seeds.
- **FR-035**: The Spec stage MUST assign stable requirement ids to functional requirements
  so Plan, Build, Verify, and Report can reference them.
- **FR-036**: The Spec stage MUST generate `requirements-checklist.md` with checks for
  clarity, acceptance, testability, scope boundary, local safety, and traceability.
- **FR-037**: The Spec stage MUST generate `spec-delta.md` that identifies added, changed,
  and impacted capabilities relative to existing project specs or previous `.sdd` records
  when such records are available.
- **FR-038**: The Spec Gate MUST route to Plan when readiness checks pass, wait-for-user
  when critical clarification remains, or retry-current when required Spec artifacts are
  malformed.
- **FR-039**: The Plan stage MUST read `spec.md`, `requirements-checklist.md`,
  `clarifications.md`, `context-summary.md`, and `spec-delta.md` before producing Plan
  artifacts.
- **FR-040**: The Plan stage MUST create `plan-inputs.md` that records accepted Spec
  inputs, readiness status, and upstream artifact references.
- **FR-041**: The Plan stage MUST create `research.md` with relevant project files,
  dependencies, commands, tests, constraints, and source references.
- **FR-042**: The Plan stage MUST create `design-options.md` when multiple viable
  implementation paths exist and record the selected approach.
- **FR-043**: The Plan stage MUST create `architecture-map.md` and
  `decision-records.md` when architectural boundaries, contracts, data flow, or dependency
  choices are affected.
- **FR-044**: The Plan stage MUST create `tasks.md` with stable task ids, dependencies,
  impacted files, completion checks, and requirement id references.
- **FR-045**: The Plan stage MUST create `task-graph.json` with machine-readable task
  dependencies and execution order.
- **FR-046**: The Plan stage MUST create `execution-waves.md` grouping tasks into safe
  sequential or parallel Build batches.
- **FR-047**: The Plan stage MUST create `verification-plan.md` mapping every functional
  requirement id to at least one test, review, command, or evidence expectation.
- **FR-048**: The Plan stage MUST create `permission-plan.md` listing expected source
  writes, commands, dependency installs, deletion, Git operations, and network operations
  that require approval.
- **FR-049**: The Plan stage MUST create `build-handoff.md` with Build Agent goal, scope,
  task order, file map, allowed commands, requirement mapping, permission plan, and stop
  conditions.
- **FR-050**: The Plan Gate MUST create `plan-gate.json` and route to Build when every
  requirement has task and verification coverage, wait-for-user when scope or permissions
  require confirmation, retry-current when required Plan artifacts are malformed, or
  rollback-to-spec when upstream requirements need changes.
- **FR-051**: The Build stage MUST read `build-handoff.md`, `tasks.md`,
  `task-graph.json`, `execution-waves.md`, `verification-plan.md`, and
  `permission-plan.md` before editing source files.
- **FR-052**: The Build stage MUST create `build-inputs.md` with accepted Plan handoff
  refs, task graph refs, verification refs, permission refs, and selected execution wave.
- **FR-053**: The Build stage MUST create `workspace-scan.md` from actual repository facts
  before creating edit previews.
- **FR-054**: The Build stage MUST create `patch-plan.md` that limits implementation to
  small batches linked to task ids and requirement ids.
- **FR-055**: The Build stage MUST create `edit-preview.json` before modifying source
  files, running commands, installing dependencies, deleting files, performing Git
  operations, or using external network access.
- **FR-056**: The Build stage MUST block edits that lack an approved task id, requirement
  id, file scope, and permission decision when the operation requires approval.
- **FR-057**: The Build stage MUST apply changes through controlled file operations that
  record changed file paths, edit reasons, and evidence refs.
- **FR-058**: The Build stage MUST generate `patch.diff` from actual workspace changes
  after applying approved edits.
- **FR-059**: The Build stage MUST run configured local checks after each patch batch and
  write output to `build-checks.log`.
- **FR-060**: The Build stage MUST run configured static analysis or security checks after
  relevant patch batches and write output to `security-checks.log` or `diff-scan.log`.
- **FR-061**: The Build stage MUST record repair attempts in `repair-log.md` when checks
  fail and repairs stay within approved scope.
- **FR-062**: The Build stage MUST avoid claiming task or requirement completion unless the
  claim is backed by `patch.diff`, `build-checks.log`, `security-checks.log`,
  `diff-scan.log`, `repair-log.md`, or another Evidence Reference.
- **FR-063**: The Build Gate MUST route to Verify when patch, checks, and evidence satisfy
  the Plan handoff, wait-for-user when approval is required, retry-current when patch or
  checks fail within valid scope, rollback-to-plan when the handoff or file map is invalid,
  or stopped when a required permission is denied.
- **FR-064**: The Verify stage MUST read `spec.md`, `verification-plan.md`, `patch.diff`,
  `build-summary.md`, `build-checks.log`, and available Build evidence before running
  verification checks.
- **FR-065**: The Verify stage MUST create `verify-inputs.md` with accepted input refs,
  requirement refs, task refs, changed file refs, and configured check refs.
- **FR-066**: The Verify stage MUST create `patch-integrity.json` verifying that changed
  files stay within approved scope and map to task ids and requirement ids.
- **FR-067**: The Verify stage MUST execute configured test commands and save raw output to
  `test-output.log`.
- **FR-068**: The Verify stage MUST save machine-readable test results as `junit.xml` when
  available and `test-summary.json` for all test executions.
- **FR-069**: The Verify stage MUST run configured lint, typecheck, or static analysis
  commands and save output to `static-checks.log`.
- **FR-070**: The Verify stage MUST run configured security scanners and save SARIF or JSON
  findings when available.
- **FR-071**: The Verify stage MUST save UI verification artifacts such as reports,
  screenshots, traces, or videos when UI checks are configured.
- **FR-072**: The Verify stage MUST run configured coverage, property-based, or mutation
  checks and save their outputs when available.
- **FR-073**: The Verify stage MUST create `review-findings.md` from patch, Spec, Plan,
  test, scan, and Build evidence.
- **FR-074**: The Verify stage MUST create `review-annotations.json` with structured file,
  line, severity, requirement id, and evidence references for actionable findings.
- **FR-075**: The Verify stage MUST avoid passing a requirement unless it is backed by at
  least one configured check, review finding state, or explicit accepted skip policy.
- **FR-076**: The Verify Gate MUST create `verify-report.md` and `verify-gate.json`, route
  to Report when required checks pass, rollback-to-build when implementation or tests fail,
  retry-current when verification commands can be rerun without code changes,
  rollback-to-plan when verification coverage is invalid, wait-for-user when a required
  command or credential needs confirmation, or stopped when policy blocks continuation.
- **FR-077**: The Report stage MUST read all required Spec, Plan, Build, Verify, Gate, and
  Evidence Reference artifacts before writing final report artifacts.
- **FR-078**: The Report stage MUST create `report-inputs.md` with accepted upstream
  artifacts, Gate decisions, evidence refs, optional artifact status, and skipped checks.
- **FR-079**: The Report stage MUST create `traceability-draft.json` before writing final
  `traceability.json`.
- **FR-080**: The Report stage MUST map every functional requirement id to final outcome,
  Plan task refs, changed file refs, Verify check refs, Evidence References, and Gate refs.
- **FR-081**: The Report stage MUST create `evidence-audit.json` identifying covered
  claims, missing evidence, skipped checks, failed checks, and residual risks.
- **FR-082**: The Report stage MUST create `run-provenance.json` with task id, run id,
  input artifact refs, output artifact refs, adapter refs, model refs, command refs,
  permission refs, Gate refs, and artifact hashes when available.
- **FR-083**: The Report stage MUST create `sbom-summary.json` when SBOM, dependency,
  license, or supply-chain metadata is available.
- **FR-084**: The Report stage MUST create `execution-report.md` as the human-readable
  summary of outcome, scope, changed files, verification, evidence, permissions, Gate
  history, risks, skipped checks, and follow-up items.
- **FR-085**: The Report stage MUST create `traceability.json` as the final
  machine-readable mapping from user goal to requirements, Plan tasks, Build changes,
  Verify checks, Evidence References, Gate decisions, and outcomes.
- **FR-086**: The Report stage MUST avoid marking the run completed when required
  requirements, changed files, checks, or claims lack traceability or accepted skip policy.
- **FR-087**: The Report Gate MUST create `final-gate.json` and route to completed when
  report, traceability, evidence audit, and required provenance checks pass, retry-current
  when final artifacts are malformed, rollback-to-verify when verification evidence is
  incomplete, rollback-to-build when patch traceability is incomplete, rollback-to-plan when
  task or requirement mappings are invalid, or stopped when policy blocks completion.

### Key Entities *(include if feature involves data)*

- **Project**: The active local repository. Key attributes include path, branch, git
  status, `.sdd` availability, and active task thread.
- **Task Thread**: A single task conversation and workflow execution intent. Key
  attributes include task id, user goal, status, active run id, current stage, and
  document package path.
- **Workflow Run**: One execution of the fixed pipeline. Key attributes include run id,
  task id, stage sequence, current stage, status, started time, and evidence package path.
- **Stage**: A workflow step such as Spec, Plan, Build, Verify, or Report. Key attributes
  include stage id, agent, adapter profile, inputs, artifacts, checks, evidence, and gate
  decision.
- **Fixed Node**: The user-facing representation of a workflow stage. Key attributes
  include stage id, display name, status, adapter profile, current messages, available
  actions, artifacts, evidence, and Gate decision.
- **Agent Adapter Profile**: A configured backend selection. Key attributes include
  adapter type, display name, availability state, cost/budget metadata, and profile id.
- **SDD Artifact**: A task document or output such as `spec.md`, `plan.md`, `patch.diff`,
  or `execution-report.md`. Key attributes include path, stage, status, and validation
  state.
- **Evidence Reference**: Logs, diff references, command outputs, test outputs, review
  findings, permission decisions, or artifact paths needed to support quality conclusions.
- **Gate Decision**: Stage decision, failed checks, reason, evidence references, and next
  runnable stage.
- **Permission Decision**: A user approval or denial for a high-risk local operation. Key
  attributes include operation type, requested scope, user decision, timestamp, and linked
  evidence.
- **Spec Intake**: The raw task capture for the Spec stage. Key attributes include the
  original goal, task title, task id, source timestamp, and normalized summary.
- **Context Summary**: The project fact package used by the Spec stage. Key attributes
  include scanned files, relevant prior `.sdd` records, discovered constraints, source
  references, and confidence notes.
- **Clarification Record**: A record of Spec-stage questions, user answers, accepted
  defaults, and assumptions. Key attributes include question id, answer, default, impact,
  and blocking state.
- **Spec Delta**: A change-oriented view of the feature specification. Key attributes
  include added capabilities, changed capabilities, impacted areas, downstream risks, and
  links to requirement ids.
- **Traceability Seed**: The initial mapping from user goal and requirement ids to planned
  downstream artifacts, checks, and evidence. Key attributes include requirement id,
  originating statement, expected Plan reference, expected Verify check, and final Report
  mapping.
- **Plan Inputs**: The accepted upstream package for the Plan stage. Key attributes include
  spec artifact refs, readiness status, clarification refs, context refs, and delta refs.
- **Research Finding**: A project discovery record used by Plan. Key attributes include
  source path, fact summary, relevance, confidence, command reference, and constraint type.
- **Design Option**: A candidate implementation approach. Key attributes include option id,
  summary, impacted areas, benefits, risks, cost, and selected state.
- **Architecture Decision**: A recorded Plan-stage decision. Key attributes include
  decision id, context, chosen option, consequences, related requirements, and affected
  contracts.
- **Task Graph**: A machine-readable decomposition of Build work. Key attributes include
  task id, requirement ids, dependencies, impacted files, execution wave, completion check,
  and verification refs.
- **Execution Wave**: A safe Build batch. Key attributes include wave id, task ids,
  allowed parallelism, required approvals, and handoff notes.
- **Verification Mapping**: The Plan-stage mapping from requirement ids to Verify checks.
  Key attributes include requirement id, check type, command, expected evidence, and
  reviewer focus.
- **Permission Plan**: The Plan-stage forecast of local operations that need approval. Key
  attributes include operation type, scope, command or path, risk, reason, and approval
  timing.
- **Build Handoff**: The execution contract passed from Plan to Build. Key attributes
  include goal, scope, task order, file map, commands, requirement mapping, permission
  plan, and stop conditions.
- **Build Inputs**: The accepted execution package for the Build stage. Key attributes
  include handoff refs, task graph refs, verification refs, permission refs, selected wave,
  and adapter profile.
- **Workspace Scan**: The repository fact scan performed before edits. Key attributes
  include existing paths, symbols, dependency facts, command availability, test entrypoints,
  dirty workspace files, and missing facts.
- **Patch Plan**: The Build-stage edit batching plan. Key attributes include batch id,
  task ids, requirement ids, target files, edit intent, approval needs, and stop condition.
- **Edit Preview**: A machine-readable preview of proposed local operations. Key
  attributes include operation id, file path or command, edit type, reason, risk level,
  task ids, requirement ids, and required approval state.
- **Patch Evidence**: The actual source change evidence produced by Build. Key attributes
  include diff path, changed file summary, task refs, requirement refs, and operation refs.
- **Build Check Result**: A local check result produced after a patch batch. Key attributes
  include command, exit code, output path, related files, related tasks, and evidence refs.
- **Repair Attempt**: A recorded Build repair loop after failed checks. Key attributes
  include failed evidence refs, repair scope, attempted edits, check reruns, result, and
  remaining issues.
- **Verify Inputs**: The accepted evidence package for the Verify stage. Key attributes
  include spec refs, verification plan refs, patch refs, build refs, check refs, changed
  files, requirement ids, and task ids.
- **Patch Integrity Check**: A Verify-stage consistency check for Build output. Key
  attributes include changed file, approved scope state, task refs, requirement refs,
  integrity status, and failed reasons.
- **Test Result**: A normalized test execution record. Key attributes include command,
  exit code, raw output path, JUnit path, failures, skipped checks, affected requirements,
  and evidence refs.
- **Static Check Result**: A normalized lint, typecheck, or static analysis record. Key
  attributes include command, exit code, output path, findings, severity, file refs, and
  evidence refs.
- **Security Finding**: A normalized security scan finding. Key attributes include scanner,
  rule id, severity, file, line, message, SARIF or JSON path, and requirement refs.
- **Ui Verification Artifact**: Evidence from UI checks. Key attributes include report
  path, screenshot path, trace path, video path, browser, viewport, and related
  requirements.
- **Coverage Finding**: Coverage or test strength evidence. Key attributes include metric
  type, threshold, measured value, output path, affected files, and policy state.
- **Review Annotation**: A structured review finding attached to a file location. Key
  attributes include file, line, severity, message, requirement id, evidence refs, and
  resolution state.
- **Report Inputs**: The accepted upstream package for the Report stage. Key attributes
  include Spec refs, Plan refs, Build refs, Verify refs, Gate refs, evidence refs, optional
  artifact status, skipped checks, and failed checks.
- **Traceability Record**: The final machine-readable requirement and evidence graph. Key
  attributes include user goal, requirement ids, task ids, changed files, checks, evidence
  refs, Gate refs, outcomes, risks, and skipped checks.
- **Evidence Audit**: The Report-stage completeness check for workflow claims. Key
  attributes include claim id, claim text, requirement id, evidence refs, coverage state,
  missing evidence, skipped policy, and residual risk.
- **Run Provenance**: A provenance record for one workflow run. Key attributes include task
  id, run id, input artifacts, output artifacts, artifact hashes, commands, adapters,
  models, permissions, Gate decisions, and timestamps.
- **Supply Chain Summary**: A summary of dependency, license, SBOM, or provenance metadata.
  Key attributes include source artifact, package refs, license refs, risk refs, scanner
  refs, and availability state.
- **Final Gate**: The closing Gate decision for Report. Key attributes include completion
  state, failed report checks, evidence refs, missing traceability, next route, rollback
  target, and completion timestamp.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A user can open a local repository, create a task thread, and start the
  workflow in under 2 minutes on a prepared workstation.
- **SC-002**: For a successful sample task, 100% of required stage documents are created
  in the expected task package paths.
- **SC-003**: For a successful sample task, 100% of required run evidence files are linked
  from the fixed node workspace or final traceability record.
- **SC-004**: A user can identify the current stage, latest artifact, and next Gate route
  within 10 seconds of opening an active task thread.
- **SC-005**: 100% of source writes, dependency installations, destructive file
  operations, Git history operations, and external network operations that require
  confirmation show an approval prompt before execution.
- **SC-006**: When Verify fails in a sample run, the user can see the failure reason,
  evidence, and rollback-to-build route without opening raw log files manually.
- **SC-007**: The final report for a completed sample run includes traceability from at
  least one requirement to its generated documents, changed files, evidence, and Gate
  decisions.
- **SC-008**: For a sample task with ambiguous scope, the Spec Node records clarification
  questions, answers or defaults, and a plan-ready Gate decision before Plan begins.
- **SC-009**: For a successful sample task, every functional requirement in `spec.md` has
  a stable id and appears in the initial traceability seeds.
- **SC-010**: For a successful sample task, every functional requirement in `spec.md` maps
  to at least one task in `tasks.md` and one check in `verification-plan.md`.
- **SC-011**: For a successful sample task, Build can start from `build-handoff.md`
  without additional planning input.
- **SC-012**: For a sample task with source writes or command execution, `permission-plan.md`
  lists the expected approval points before Build begins.
- **SC-013**: For a successful sample Build, every changed file in `patch.diff` maps to at
  least one task id and one requirement id.
- **SC-014**: For a successful sample Build, `workspace-scan.md` and `edit-preview.json`
  exist before source files are modified.
- **SC-015**: For a successful sample Build, local check output is saved in
  `build-checks.log` and linked from `build-summary.md`.
- **SC-016**: For a Build with failed checks, `repair-log.md` records the failed evidence,
  repair attempts, and final Gate route.
- **SC-017**: For a successful sample Verify, every changed file in `patch.diff` appears in
  `patch-integrity.json` with approved scope and requirement coverage.
- **SC-018**: For a successful sample Verify, `test-summary.json` and `verify-report.md`
  link test results to requirement ids or accepted skip policy.
- **SC-019**: For a Verify failure, `verify-gate.json` records failed checks, affected
  requirements, evidence refs, next route, and rollback target.
- **SC-020**: For a UI-affecting sample task with configured UI checks, Verify preserves at
  least one report, screenshot, trace, or equivalent UI artifact.
- **SC-021**: For a completed sample run, every functional requirement in `traceability.json`
  has an outcome, task ref, file ref or accepted no-code rationale, check ref, and evidence
  ref.
- **SC-022**: For a completed sample run, `evidence-audit.json` contains no blocking
  missing-evidence entries.
- **SC-023**: For a completed sample run, `execution-report.md` links final outcome,
  changed files, verification results, permission decisions, Gate history, and residual
  risks.
- **SC-024**: For a completed sample run, `final-gate.json` records the final completion
  decision and any skipped optional artifacts.

## Assumptions

- The MVP supports one local project and one active task thread at a time.
- The MVP runs locally on the user's machine and uses local filesystem access for `.sdd`
  documents and evidence.
- The active repository is a Git repository or can still run in a degraded mode with Git
  features unavailable.
- `.sdd/config.yaml` defines the fixed pipeline, Agent Adapter profiles, stage artifacts,
  and permission policies used by the app.
- SDD documents and run evidence are the source of truth for the fixed node workspace.
- Agent Adapter availability can be checked before stage execution through local command
  discovery, credential checks, or configured endpoint checks.
- Remote execution clusters, cloud sync, team collaboration, concurrent runs, and
  multi-project workflows are outside the first release.
