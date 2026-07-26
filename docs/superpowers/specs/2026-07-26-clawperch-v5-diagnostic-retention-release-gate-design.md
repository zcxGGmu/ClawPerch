# ClawPerch V5 Phase 9 Diagnostic Retention & Release Gate Design

> Date: 2026-07-26
> Status: Phase 9 post-MVP hardening spec
> Scope: diagnostic retention visibility, adapter-run summary retention, and release-gate aggregation
> Related ADR: `docs/architecture/adr-0006-diagnostic-retention-release-gate.md`
> Prior checkpoint: `493a086 test: 巩固 Phase 8 真实来源发布门禁`

## 1. Goal

Phase 9 hardens the completed Phase 8 read-only line by making diagnostic retention explicit, bounded, and visible in Settings.

The work must keep the existing safety model unchanged:

- fixture mode remains deterministic;
- real providers remain disabled by default;
- Local Scanner remains allowlist-only and metadata/summaries-only;
- raw provider payloads are never persisted;
- logs ingestion beyond checked-in fixture summaries remains disabled;
- `local-guarded` mutations remain disabled;
- dangerous commands remain blocked by Command Broker.

## 2. Non-Goals

Phase 9 does not add:

- real logs ingestion;
- raw adapter stdout/stderr retention;
- local file content persistence;
- broad scanner access;
- new real-source provider kinds;
- guarded or dangerous command execution;
- age-based retention settings;
- cloud CI execution proof.

## 3. Current State

Current storage and UI already include:

- `settings.debugRetentionEnabled`, defaulting to `false`;
- `settings.snapshotRetentionCount`, defaulting to `25`;
- Runtime Snapshot count retention through `enforce_snapshot_retention`;
- sanitized `adapter_runs` persistence used by source health history;
- Settings copy that shows whether debug retention is enabled.

Missing pieces:

- adapter-run summaries are not pruned by the same retention boundary;
- Settings does not show retained diagnostic counts;
- there is no Tauri command for a sanitized diagnostic retention status;
- no focused Phase 9 gate proves the diagnostic policy and release-gate script wiring.

## 4. Diagnostic Retention Contract

Add a Tauri-owned status object:

```json
{
  "debugRetentionEnabled": false,
  "snapshotRetentionCount": 25,
  "retainedSnapshots": 4,
  "retainedAdapterRuns": 4,
  "adapterRunRetentionCount": 25,
  "rawPayloadRetention": "blocked"
}
```

Rules:

- `rawPayloadRetention` is always `blocked`.
- Counts are integers derived from SQLite rows only.
- The command does not include local paths, source labels, source reasons, adapter stdout/stderr, prompts, commands, logs, or provider payloads.
- Adapter-run summaries are retained by count using `snapshotRetentionCount`.
- `debugRetentionEnabled` does not weaken privacy. In Phase 9 it is a visible policy flag only, not permission to keep raw payloads.

## 5. UI Behavior

Settings adds a read-only diagnostic retention block:

- `诊断保留` shows `关闭` or `开启`;
- `快照保留` shows current count and configured limit;
- `运行摘要保留` shows current count and configured limit;
- `原始 payload` shows `阻止`;
- copy explicitly says diagnostics retain sanitized summaries only.

The block must not create new source reads or commands. It uses `get_diagnostic_retention_status` through a service boundary.

## 6. Storage Behavior

Add storage functions:

- count Runtime Snapshots;
- count adapter-run summaries;
- enforce adapter-run summary retention by count;
- return `DiagnosticRetentionStatus` from current settings and counts.

When `refresh_runtime_snapshot` persists an adapter run, it must prune adapter-run summaries to the configured count after the run is inserted.

Retention errors must return typed storage errors and sanitized messages.

## 7. Verification Gate

Add `scripts/verify_phase9_diagnostic_retention_gate.py` and root script:

```bash
pnpm verify:phase9-diagnostics-gate
```

The gate must verify:

- root package script wiring;
- ADR/spec/plan files exist and include blocked-scope tokens;
- focused Rust diagnostic retention tests pass;
- focused frontend settings/diagnostics tests pass;
- Command Broker dangerous-block regression passes;
- sensitive-marker scan passes;
- `git diff --check` passes.

The gate should reference the Phase 8 release gate as the upstream read-only source boundary, but it does not need to rerun the full Phase 8 gate on every focused diagnostic pass.

## 8. Red Test Requirements

Start implementation with failing tests:

- Rust storage test for adapter-run retention pruning;
- Rust command test for `get_diagnostic_retention_status`;
- frontend service test for parsing the diagnostic retention IPC envelope;
- SettingsPanel test for rendering sanitized diagnostic retention state;
- verification script test by running the new gate before it exists.

## 9. Self-Review

- Placeholder scan: no unresolved placeholders are intentionally left.
- Scope check: the design is a hardening slice and does not enable logs ingestion, mutations, dangerous commands, broad scanner access, or raw payload persistence.
- Boundary check: Tauri/SQLite owns counts and retention; React only renders typed status.
- Privacy check: the status object is counts and policy only.
- Verification check: the new gate keeps Phase 8 safety boundaries visible while adding focused diagnostic retention proof.
