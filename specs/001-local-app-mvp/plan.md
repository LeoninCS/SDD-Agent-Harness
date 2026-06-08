# Implementation Plan: Local App MVP

## Goal

Build a local desktop App that wraps AI coding agents with fixed SDD workflow nodes and Harness constraints.

## MVP Scope

The first product version targets:

- one local project
- one active task thread
- fixed `Spec -> Plan -> Build -> Verify -> Report` nodes
- `.sdd/tasks/<task-id>/` task artifacts
- `.sdd/runs/<run-id>/` run evidence
- visible fixed node switcher
- Adapter preflight, permission, Gate, report, and traceability records

## Current Code State

The repository currently contains the early runtime and executor skeleton:

- Python runtime package in `apps/runtime-py`
- Go executor package in `apps/executor-go`
- `.sdd/config.yaml` with the fixed five-stage workflow
- `specs/001-local-app-mvp/` as the single documentation source

The runtime currently loads `.sdd/config.yaml` and prints the configured workflow. The
executor currently exposes a `status` command.

## Architecture

```text
Electron Desktop
  -> React UI
  -> Python Runtime
  -> Go Executor
  -> Project .sdd
```

Runtime owns workflow state. UI renders AppState. Executor owns local file, Git, command, and test previews.

## Target Packages

| Path | Role |
|---|---|
| `apps/runtime-py` | SDD runtime, artifact writer, run evidence writer, Gate records |
| `apps/executor-go` | Local operation preview executor |
| `apps/desktop` | Electron shell and IPC bridge |
| `apps/ui` | React fixed-node workspace |
| `tests` | Runtime, executor, UI, and desktop checks |

## Next Implementation Order

1. Generate `.sdd/tasks/<task-id>/` and `.sdd/runs/<run-id>/` from runtime.
2. Add runtime state output for one active run and five fixed nodes.
3. Add placeholder artifact writers for Spec, Plan, Build, Verify, and Report.
4. Add Gate record writers and traceability skeleton.
5. Add executor preview contracts for file, command, Git, and test operations.
6. Add Electron desktop shell and React fixed-node workspace.
7. Wire node actions to runtime events.
8. Replace placeholder Build with Codex adapter execution.
9. Replace placeholder Verify with Claude Code/CC adapter execution.
10. Replace placeholder Spec, Plan, and Report with OpenAI API adapter execution.

## Validation

```bash
npm run runtime:check
npm run executor:check
```
