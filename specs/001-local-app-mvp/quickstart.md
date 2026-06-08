# Quickstart: Local App MVP Validation

## Goal

Validate the current runtime and executor skeleton, then provide the target validation path for the full MVP.

## Preconditions

- Repository has `.sdd/config.yaml`.
- Python 3 and Go are available.

Install runtime dependencies when needed:

```bash
npm run runtime:deps
```

## Scenario 1: Validate Runtime Config Loading

Run:

```bash
npm run runtime -- run --task TASK-001
```

Expected result:

```text
SDD run started: TASK-001
Loaded workflow: spec -> plan -> build -> verify -> report
```

## Scenario 2: Validate Runtime Syntax

Run:

```bash
npm run runtime:check
```

Expected result: Python modules compile successfully.

## Scenario 3: Validate Executor

Run:

```bash
npm run executor -- status
```

Expected result:

```text
sdd-executor ready
```

## Scenario 4: Validate Executor Tests

Run:

```bash
npm run executor:check
```

Expected result: Go tests pass.

## Target MVP Validation

After runtime artifact generation and UI are implemented, validation should cover:

- creating `.sdd/tasks/<task-id>/`
- creating `.sdd/runs/<run-id>/`
- generating Spec, Plan, Build, Verify, and Report artifacts
- writing Gate records and evidence refs
- reading runtime state
- rendering the fixed node workspace
- running desktop and UI contract tests

Target commands:

```bash
npm test
npm run ui:build
```
