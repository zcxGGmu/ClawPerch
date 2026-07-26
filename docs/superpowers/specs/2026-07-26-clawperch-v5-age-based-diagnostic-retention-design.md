# ClawPerch V5 Phase 11 Age-Based Diagnostic Retention Design

> Date: 2026-07-26
> Status: Phase 11 post-MVP hardening spec
> Scope: age-based pruning for sanitized diagnostic rows
> Related ADR: `docs/architecture/adr-0008-age-based-diagnostic-retention.md`
> Prior checkpoint: `81ba141 ci: 添加 Phase 10 发布门禁自动化`

## 1. Goal

Phase 11 extends the Phase 9 diagnostic-retention boundary from count-only retention to count-and-age retention.

The work must keep the existing safety model unchanged:

- fixture mode remains deterministic;
- real providers remain disabled by default;
- Local Scanner remains allowlist-only and metadata/summaries-only;
- logs ingestion beyond checked-in fixture summaries remains disabled;
- `local-guarded` mutations remain disabled;
- dangerous commands remain blocked by Command Broker;
- raw provider payload persistence remains blocked.

## 2. Non-Goals

Phase 11 does not add:

- real logs ingestion;
- raw adapter stdout/stderr retention;
- raw provider payload retention;
- local file content persistence;
- broad scanner access;
- guarded or dangerous command execution;
- new provider kinds;
- separate retention policies per provider.

## 3. Current State

The current app already has:

- `settings.snapshotRetentionCount`, defaulting to `25`;
- `settings.debugRetentionEnabled`, defaulting to `false`;
- Runtime Snapshot count retention through `enforce_snapshot_retention`;
- adapter-run summary count retention through `enforce_adapter_run_retention`;
- Tauri `get_diagnostic_retention_status`;
- frontend `diagnosticsService`;
- Settings `诊断保留` status block;
- `pnpm verify:phase9-diagnostics-gate`;
- CI wiring for Phase 8/9 gates through Phase 10.

Missing pieces:

- there is no age limit for old sanitized Runtime Snapshots;
- there is no age limit for old sanitized adapter-run summaries;
- Settings does not expose the active age policy;
- release gates do not prove stale diagnostic rows are pruned by timestamp.

## 4. Retention Contract

Add one setting:

```json
{
  "diagnosticRetentionMaxAgeDays": 30
}
```

Rules:

- valid range: `1` through `365`;
- default: `30`;
- persisted in the existing `settings.value_json` envelope;
- read-after-write validation must reject invalid or missing persisted values unless migrated through defaults;
- applies to both Runtime Snapshots and adapter-run summaries;
- count retention still applies first or second; final storage must satisfy both count and age limits;
- `debugRetentionEnabled` does not change raw payload policy.

Diagnostic status extends to:

```json
{
  "debugRetentionEnabled": false,
  "snapshotRetentionCount": 25,
  "diagnosticRetentionMaxAgeDays": 30,
  "retainedSnapshots": 4,
  "retainedAdapterRuns": 4,
  "adapterRunRetentionCount": 25,
  "rawPayloadRetention": "blocked",
  "oldestRetainedSnapshotAt": "2026-07-20T00:00:00Z",
  "oldestRetainedAdapterRunAt": "2026-07-20T00:00:01Z"
}
```

Timestamp fields are optional and may be omitted or `null` when no rows are retained. They are sanitized timestamps only.

## 5. Storage Behavior

Add storage functions:

- prune Runtime Snapshots where `created_at` is older than `now - diagnosticRetentionMaxAgeDays`;
- prune adapter-run summaries where `started_at` is older than `now - diagnosticRetentionMaxAgeDays`;
- return oldest retained Runtime Snapshot timestamp;
- return oldest retained adapter-run timestamp.

Implementation rules:

- compare RFC3339 timestamps using parsed UTC time, not lexical assumptions;
- invalid persisted timestamps are treated as validation failures on read;
- pruning old rows must never widen access to source payloads;
- retention cleanup runs after accepted snapshot/adapter-run persistence and after settings save;
- cache clearing behavior remains unchanged.

## 6. UI Behavior

Settings extends the `诊断保留` block:

- numeric input: `诊断最大保留天数`;
- saved through the existing settings service;
- status copy shows `时间保留 <N> 天`;
- oldest retained snapshot and adapter-run timestamps are shown when present;
- raw payload state remains `阻止`;
- copy says diagnostics retain sanitized summaries only.

The UI must not render raw provider details, raw paths, prompts, full commands, log bodies, adapter stdout/stderr, or source payloads.

## 7. Verification Gate

Add a focused gate:

```bash
pnpm verify:phase11-age-retention-gate
python3 scripts/verify_phase11_age_retention_gate.py
```

The gate must verify:

- root package script wiring;
- ADR/spec/plan files exist and mention blocked scopes;
- Rust age-retention tests pass;
- frontend diagnostics/settings tests pass;
- Phase 9 diagnostics gate still passes;
- Command Broker dangerous-block regression remains covered through Phase 9;
- sensitive-marker scan passes;
- `git diff --check` passes.

Phase 11 does not replace Phase 8/9/10 gates. It adds an age-retention slice and must keep `pnpm verify:phase10-ci-gate`, `pnpm verify:phase9-diagnostics-gate`, and `pnpm verify:phase8-release-gate` green before checkpoint close.

## 8. Red Test Requirements

Start implementation with failing tests:

- Rust settings test proving `diagnosticRetentionMaxAgeDays` defaults to `30` and rejects `0` / `366`;
- Rust storage test proving old Runtime Snapshots and adapter runs are pruned by age;
- Rust command test proving diagnostic status includes age policy and oldest retained timestamps without payloads;
- frontend settings-service test proving the new setting is parsed and saved;
- frontend diagnostics-service test proving malformed raw-payload or malformed age status is rejected;
- SettingsPanel test proving Chinese age-retention UI copy renders and saves;
- Phase 11 gate failure before the script exists.

## 9. Self-Review

- Placeholder scan: no unresolved placeholders are intentionally left.
- Scope check: this is a diagnostic-retention hardening slice only.
- Boundary check: Tauri/SQLite owns retention; React renders typed status.
- Privacy check: raw payload retention remains `blocked`.
- Safety check: logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, and raw provider payload persistence remain outside scope.
- Verification check: Phase 11 adds a focused gate and keeps existing Phase 8/9/10 gates as release boundaries.
