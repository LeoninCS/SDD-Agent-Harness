# Tasks: Local App MVP

## Completed

- [X] Create Python runtime package in `apps/runtime-py`.
- [X] Create Go executor package in `apps/executor-go`.
- [X] Add `.sdd/config.yaml` with fixed `spec -> plan -> build -> verify -> report` workflow.
- [X] Add runtime config loading and validation.
- [X] Add runtime CLI `run --task`.
- [X] Add Go executor CLI `status`.
- [X] Consolidate project documentation into `specs/001-local-app-mvp/`.

## Runtime Foundation

- [ ] Add run id support to runtime CLI.
- [ ] Add goal support to runtime CLI.
- [ ] Create `.sdd/tasks/<task-id>/` when a run starts.
- [ ] Create `.sdd/runs/<run-id>/` when a run starts.
- [ ] Write `.sdd/runs/<run-id>/run.json`.
- [ ] Write `.sdd/runs/<run-id>/events.jsonl`.
- [ ] Add runtime `state` command.
- [ ] Add AppState model for one project, one task thread, one active run, and five fixed nodes.

## Artifact Writers

- [ ] Write Spec placeholder artifacts from `spec.md` requirements.
- [ ] Write Plan placeholder artifacts from `spec.md` requirements.
- [ ] Write Build placeholder artifacts from `spec.md` requirements.
- [ ] Write Verify placeholder artifacts from `spec.md` requirements.
- [ ] Write Report placeholder artifacts from `spec.md` requirements.
- [ ] Validate required artifact paths for every stage.

## Gate And Evidence

- [ ] Add GateDecision model.
- [ ] Write per-stage Gate records under `.sdd/runs/<run-id>/gates/`.
- [ ] Add EvidenceRef model.
- [ ] Link task artifacts from run evidence.
- [ ] Add permission decision record model.
- [ ] Add traceability skeleton writer.

## Reference Adoption

- [ ] Add JSON Schema contracts for ArtifactRef, EvidenceRef, GateDecision, PermissionDecision, and TraceabilityEdge.
- [ ] Mirror JSON Schema contracts with Pydantic runtime models.
- [ ] Add stable id generation for requirements, tasks, checks, evidence, and gates.
- [ ] Add JUnit XML parser contract for Verify Node.
- [ ] Add SARIF parser contract for Semgrep, CodeQL, and review annotations.
- [ ] Add coverage XML parser contract for coverage evidence.
- [ ] Add OPA/Rego policy placeholder for file, command, network, dependency, delete, and Git operations.
- [ ] Add OpenTelemetry span/event envelope for node runs, commands, adapters, and gates.
- [ ] Add provenance skeleton inspired by SLSA and in-toto.
- [ ] Add SBOM summary placeholder for CycloneDX and SPDX outputs.

## Executor

- [ ] Add file operation preview contract.
- [ ] Add command execution preview contract.
- [ ] Add Git status preview contract.
- [ ] Add test command preview contract.

## Desktop And UI

- [ ] Create Electron desktop shell in `apps/desktop`.
- [ ] Create React UI in `apps/ui`.
- [ ] Render task start view.
- [ ] Render fixed node workspace.
- [ ] Render SDD artifacts, evidence, and Gate details.
- [ ] Wire Continue, Ask, Approve, and Rollback actions to runtime events.

## Adapter Execution

- [ ] Add adapter profile config model.
- [ ] Add adapter preflight checks.
- [ ] Implement Codex adapter execution for Build.
- [ ] Implement Claude Code/CC adapter execution for Verify.
- [ ] Implement OpenAI API adapter execution for Spec, Plan, and Report.

## Validation

```bash
npm run runtime:check
npm run executor:check
```
