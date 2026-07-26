# ClawPerch V5 Phase 11 Age-Based Diagnostic Retention Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add age-based pruning for sanitized diagnostic rows while preserving count retention, raw-payload blocking, fixture determinism, source allowlists, and dangerous-command blocking.

**Architecture:** Tauri/SQLite remains the authoritative retention boundary. App settings gain `diagnosticRetentionMaxAgeDays`; storage prunes Runtime Snapshots and adapter-run summaries by both count and age. React reads typed settings and diagnostic status only, then renders Chinese Settings copy without raw provider payloads.

**Tech Stack:** Rust + rusqlite + Cargo tests, TypeScript + Vitest + React Testing Library, Python verification script, pnpm workspace scripts, existing Phase 8/9/10 release gates.

---

## Files

- Modify: `apps/desktop/src-tauri/src/storage/settings.rs` for the new persisted setting and validation.
- Modify: `apps/desktop/src-tauri/src/storage/snapshots.rs` for age pruning and oldest-retained timestamps.
- Modify: `apps/desktop/src-tauri/src/storage/mod.rs` to export age-retention helpers.
- Modify: `apps/desktop/src-tauri/src/commands/runtime_snapshot.rs` to enforce age retention after accepted refreshes.
- Modify: `apps/desktop/src-tauri/src/commands/settings.rs` to enforce retention after settings saves.
- Test: `apps/desktop/src-tauri/tests/diagnostic_retention.rs` for Red/Green Rust coverage.
- Modify: `apps/desktop/src/services/settingsService.ts` and `apps/desktop/src/services/settingsService.test.ts`.
- Modify: `apps/desktop/src/services/diagnosticsService.ts` and `apps/desktop/src/services/diagnosticsService.test.ts`.
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx` and `apps/desktop/src/features/settings/SettingsPanel.test.tsx`.
- Create: `scripts/verify_phase11_age_retention_gate.py`.
- Modify: `package.json` to add `verify:phase11-age-retention-gate`.
- Modify: `README.md` to document the Phase 11 local gate after implementation.
- Modify: `tasks/todo.md`, `tasks/clawperch-v5-development-checklist.md`, and `tasks/next-startup-prompt.md` for checkpoint handoff.

## Scope Guardrails

- Do not enable logs ingestion.
- Do not enable local-guarded mutations.
- Do not enable dangerous command execution.
- Do not broaden Local Scanner access.
- Do not persist raw prompts, full commands, full log bodies, adapter stdout/stderr, raw provider payloads, or raw local paths.
- Keep `rawPayloadRetention` equal to `blocked`.

### Task 1: Planning Checkpoint

**Files:**
- Create: `docs/architecture/adr-0008-age-based-diagnostic-retention.md`
- Create: `docs/superpowers/specs/2026-07-26-clawperch-v5-age-based-diagnostic-retention-design.md`
- Create: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase11-age-based-diagnostic-retention.md`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Write ADR 0008 and the Phase 11 spec**

Document the count-and-age retention policy, new setting, status fields, non-goals, and blocked high-risk scopes.

- [ ] **Step 2: Write this implementation plan**

Include exact files, Red tests, Green implementation, verification commands, and checkpoint handoff rules.

- [ ] **Step 3: Run docs checks**

Run:

```bash
python3 - <<'PY'
from pathlib import Path

terms = ["T" + "BD", "TO" + "DO", "FIX" + "ME", "la" + "ter", "fill " + "in"]
paths = [
    Path("docs/architecture/adr-0008-age-based-diagnostic-retention.md"),
    Path("docs/superpowers/specs/2026-07-26-clawperch-v5-age-based-diagnostic-retention-design.md"),
    Path("docs/superpowers/plans/2026-07-26-clawperch-v5-phase11-age-based-diagnostic-retention.md"),
]
matches = []
for path in paths:
    text = path.read_text(encoding="utf-8")
    for term in terms:
        if term in text:
            matches.append(f"{path}: contains {term}")
if matches:
    raise SystemExit("\n".join(matches))
PY
git diff --check
```

Expected: `rg` returns no unresolved placeholders and `git diff --check` passes.

### Task 2: Rust Settings and Storage Red Tests

**Files:**
- Modify: `apps/desktop/src-tauri/tests/diagnostic_retention.rs`

- [ ] **Step 1: Add failing settings validation tests**

Add tests shaped like:

```rust
#[test]
fn diagnostic_age_retention_defaults_to_thirty_days() {
    let settings = AppSettings::default();

    assert_eq!(settings.diagnostic_retention_max_age_days, 30);
}

#[test]
fn diagnostic_age_retention_rejects_invalid_bounds() {
    let (_temp_dir, storage) = migrated_storage();

    for invalid_days in [0, 366] {
        let settings = AppSettings {
            diagnostic_retention_max_age_days: invalid_days,
            ..AppSettings::default()
        };

        let error = storage
            .save_settings(&settings)
            .expect_err("invalid diagnostic retention age should be rejected");
        assert_eq!(error.code(), clawperch_desktop::storage::StorageErrorCode::ValidationFailed);
    }
}
```

- [ ] **Step 2: Add failing age-pruning tests**

Add tests shaped like:

```rust
#[test]
fn diagnostic_age_retention_prunes_old_snapshots_and_adapter_runs() {
    let (_temp_dir, storage) = migrated_storage();
    let settings = AppSettings {
        snapshot_retention_count: 25,
        diagnostic_retention_max_age_days: 7,
        ..AppSettings::default()
    };
    storage.save_settings(&settings).expect("settings should save");

    persist_runtime_snapshot_at(&storage, "old", "2026-07-01T00:00:00Z");
    persist_runtime_snapshot_at(&storage, "new", "2026-07-25T00:00:00Z");
    persist_adapter_run_at(&storage, "old", "2026-07-01T00:00:00Z");
    persist_adapter_run_at(&storage, "new", "2026-07-25T00:00:00Z");

    storage
        .enforce_diagnostic_age_retention("2026-07-26T00:00:00Z", 7)
        .expect("age retention should prune stale rows");

    assert_eq!(storage.runtime_snapshot_ids().unwrap(), vec!["new"]);
    assert_eq!(storage.adapter_run_ids().unwrap(), vec!["new"]);
}
```

- [ ] **Step 3: Add failing diagnostic status tests**

Add assertions for `diagnostic_retention_max_age_days`, `oldest_retained_snapshot_at`, and `oldest_retained_adapter_run_at`, plus a serialized-status check that forbidden markers and `/Users/` are absent.

- [ ] **Step 4: Run Red Rust tests**

Run:

```bash
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test diagnostic_retention
```

Expected: fail because age-retention settings, storage helpers, and status fields do not exist.

### Task 3: Rust Implementation

**Files:**
- Modify: `apps/desktop/src-tauri/src/storage/settings.rs`
- Modify: `apps/desktop/src-tauri/src/storage/snapshots.rs`
- Modify: `apps/desktop/src-tauri/src/storage/mod.rs`
- Modify: `apps/desktop/src-tauri/src/commands/runtime_snapshot.rs`
- Modify: `apps/desktop/src-tauri/src/commands/settings.rs`

- [ ] **Step 1: Add settings field and validation**

Add to `AppSettings`:

```rust
pub diagnostic_retention_max_age_days: u64,
```

Default it to `30`, patch it through `AppSettingsPatch`, and validate `1..=365`.

- [ ] **Step 2: Add age-pruning storage helpers**

Implement helpers that parse RFC3339 timestamps and delete rows older than the cutoff:

```rust
pub fn enforce_diagnostic_age_retention(
    connection: &Connection,
    now_utc: &str,
    max_age_days: u64,
) -> StorageResult<()>
```

The helper should call focused `DELETE FROM runtime_snapshots WHERE created_at < ?1` and `DELETE FROM adapter_runs WHERE started_at < ?1` statements after computing an RFC3339 cutoff.

- [ ] **Step 3: Add oldest timestamp helpers**

Return `Option<String>` for the oldest retained snapshot and adapter-run timestamps after validating stored rows.

- [ ] **Step 4: Extend diagnostic status**

Add fields:

```rust
pub diagnostic_retention_max_age_days: u64,
pub oldest_retained_snapshot_at: Option<String>,
pub oldest_retained_adapter_run_at: Option<String>,
```

- [ ] **Step 5: Enforce age retention on refresh and settings save**

After count retention runs, call age retention using current UTC time and `settings.diagnostic_retention_max_age_days`.

- [ ] **Step 6: Run Green Rust verification**

Run:

```bash
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test diagnostic_retention
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test runtime_snapshot_command
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test source_health_history
```

Expected: all pass.

### Task 4: Frontend Red Tests

**Files:**
- Modify: `apps/desktop/src/services/settingsService.test.ts`
- Modify: `apps/desktop/src/services/diagnosticsService.test.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.test.tsx`

- [ ] **Step 1: Add failing settings-service tests**

Assert `diagnosticRetentionMaxAgeDays` parses from IPC, defaults to `30`, saves through the settings service, and rejects `0` / `366` client-side.

- [ ] **Step 2: Add failing diagnostics-service tests**

Assert diagnostic status accepts:

```ts
diagnosticRetentionMaxAgeDays: 30,
oldestRetainedSnapshotAt: "2026-07-20T00:00:00Z",
oldestRetainedAdapterRunAt: "2026-07-20T00:00:01Z",
rawPayloadRetention: "blocked",
```

Also assert malformed age values and any non-`blocked` raw payload state are rejected.

- [ ] **Step 3: Add failing SettingsPanel UI test**

Assert Chinese copy renders `诊断最大保留天数`, `时间保留 30 天`, oldest retained timestamps, and saves `{ diagnosticRetentionMaxAgeDays: 14 }`.

- [ ] **Step 4: Run Red frontend tests**

Run:

```bash
pnpm --filter @clawperch/desktop test -- --run diagnosticsService SettingsPanel settingsService
```

Expected: fail because services and Settings UI do not yet include the age setting/status.

### Task 5: Frontend Implementation

**Files:**
- Modify: `apps/desktop/src/services/settingsService.ts`
- Modify: `apps/desktop/src/services/diagnosticsService.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx`

- [ ] **Step 1: Extend settings types and validation**

Add `diagnosticRetentionMaxAgeDays` to `AppSettings`, default settings, patch validation, and browser fallback persistence.

- [ ] **Step 2: Extend diagnostics status parsing**

Add `diagnosticRetentionMaxAgeDays`, `oldestRetainedSnapshotAt?: string`, and `oldestRetainedAdapterRunAt?: string` while keeping `rawPayloadRetention` restricted to `"blocked"`.

- [ ] **Step 3: Render and save Settings UI**

Add a numeric input named `诊断最大保留天数`, save it through `settingsService.save`, and render sanitized status copy.

- [ ] **Step 4: Run Green frontend verification**

Run:

```bash
pnpm --filter @clawperch/desktop test -- --run diagnosticsService SettingsPanel settingsService
pnpm --filter @clawperch/desktop typecheck
```

Expected: all pass.

### Task 6: Phase 11 Verification Gate

**Files:**
- Create: `scripts/verify_phase11_age_retention_gate.py`
- Modify: `package.json`
- Modify: `README.md`

- [ ] **Step 1: Run Red gate**

Run:

```bash
python3 scripts/verify_phase11_age_retention_gate.py
```

Expected: fail because the script does not exist.

- [ ] **Step 2: Implement the gate and package script**

The script must verify root script wiring, docs tokens, focused Rust tests, focused frontend tests, Phase 9 gate, sensitive-marker scan, and `git diff --check`.

Add to `package.json`:

```json
"verify:phase11-age-retention-gate": "python3 scripts/verify_phase11_age_retention_gate.py"
```

- [ ] **Step 3: Update README**

Document:

```bash
pnpm verify:phase11-age-retention-gate
```

State that Phase 11 adds count-and-age retention only and does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, or raw provider payload persistence.

- [ ] **Step 4: Run Green gate**

Run:

```bash
pnpm verify:phase11-age-retention-gate
```

Expected: pass.

### Task 7: Full Verification and Handoff

**Files:**
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Run final verification**

Run:

```bash
pnpm verify:phase11-age-retention-gate
pnpm verify:phase10-ci-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml
cargo clippy --manifest-path apps/desktop/src-tauri/Cargo.toml -- -D warnings
pnpm test
pnpm typecheck
pnpm build
git diff --check
```

Expected: all pass.

- [ ] **Step 2: Update status documents**

Record completed scope, blocked scope, Red/Green evidence, and the latest commit SHA. Keep the next-startup prompt explicit about not enabling logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, or raw payload persistence without another spec/ADR.

- [ ] **Step 3: Commit with Chinese message**

Run:

```bash
git add docs/architecture/adr-0008-age-based-diagnostic-retention.md docs/superpowers/specs/2026-07-26-clawperch-v5-age-based-diagnostic-retention-design.md docs/superpowers/plans/2026-07-26-clawperch-v5-phase11-age-based-diagnostic-retention.md apps/desktop/src-tauri apps/desktop/src scripts package.json README.md tasks
git commit -m "feat: 添加 Phase 11 诊断年龄保留策略"
```

Expected: commit succeeds after verification.

## Self-Review Checklist for Implementers

- [ ] Age retention applies to both Runtime Snapshots and adapter-run summaries.
- [ ] Count retention remains active.
- [ ] `rawPayloadRetention` remains `blocked`.
- [ ] Diagnostic status includes no raw paths, payloads, prompts, commands, logs, stdout, or stderr.
- [ ] Settings UI copy remains Chinese.
- [ ] Phase 8/9/10 gates remain green before checkpoint close.
