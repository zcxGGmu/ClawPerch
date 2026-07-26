# ClawPerch V5 Phase 9 Diagnostic Retention & Release Gate Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make diagnostic retention explicit, bounded, visible, and release-gated without enabling logs ingestion, mutations, dangerous commands, broad scanner access, or raw provider payload persistence.

**Architecture:** Tauri/SQLite owns diagnostic counts and adapter-run summary retention. React reads a typed diagnostics service result and renders policy/counts in Settings. A focused Phase 9 verification script proves the new boundary and keeps Phase 8 safety constraints visible.

**Tech Stack:** Rust + rusqlite + Cargo tests, TypeScript + Vitest + React Testing Library, Python verification script, pnpm workspace scripts.

---

## Files

- Create: `docs/architecture/adr-0006-diagnostic-retention-release-gate.md`
- Create: `docs/superpowers/specs/2026-07-26-clawperch-v5-diagnostic-retention-release-gate-design.md`
- Create: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase9-diagnostic-retention-release-gate.md`
- Create: `apps/desktop/src/services/diagnosticsService.ts`
- Create: `apps/desktop/src/services/diagnosticsService.test.ts`
- Create: `apps/desktop/src-tauri/tests/diagnostic_retention.rs`
- Create: `scripts/verify_phase9_diagnostic_retention_gate.py`
- Modify: `apps/desktop/src-tauri/src/storage/snapshots.rs`
- Modify: `apps/desktop/src-tauri/src/storage/mod.rs`
- Modify: `apps/desktop/src-tauri/src/commands/settings.rs`
- Modify: `apps/desktop/src-tauri/src/lib.rs`
- Modify: `apps/desktop/src-tauri/src/commands/runtime_snapshot.rs`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.test.tsx`
- Modify: `package.json`
- Modify: `README.md`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

### Task 1: Spec, ADR, Plan, and Initial Status

**Files:**
- Create: `docs/architecture/adr-0006-diagnostic-retention-release-gate.md`
- Create: `docs/superpowers/specs/2026-07-26-clawperch-v5-diagnostic-retention-release-gate-design.md`
- Create: `docs/superpowers/plans/2026-07-26-clawperch-v5-phase9-diagnostic-retention-release-gate.md`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`

- [ ] **Step 1: Write the ADR and spec**

Record that Phase 9 keeps the following scopes blocked:

```text
logs ingestion
local-guarded mutations
dangerous command execution
broad scanner access
raw provider payload persistence
```

- [ ] **Step 2: Write this implementation plan**

Include explicit Red tests and verification commands before implementation.

- [ ] **Step 3: Run docs placeholder and whitespace checks**

Run:

```bash
python3 -c 'from pathlib import Path; paths=[Path("docs/architecture/adr-0006-diagnostic-retention-release-gate.md"), Path("docs/superpowers/specs/2026-07-26-clawperch-v5-diagnostic-retention-release-gate-design.md"), Path("docs/superpowers/plans/2026-07-26-clawperch-v5-phase9-diagnostic-retention-release-gate.md")]; needles=["PENDING_MARKER","FILL_ME_IN"]; hits=[f"{p}:{n}" for p in paths for n in needles if n in p.read_text(encoding="utf-8")]; print("\\n".join(hits)); raise SystemExit(1 if hits else 0)'
git diff --check
```

Expected: `rg` finds no unresolved placeholders; `git diff --check` exits 0.

### Task 2: Rust Diagnostic Retention Boundary

**Files:**
- Create: `apps/desktop/src-tauri/tests/diagnostic_retention.rs`
- Modify: `apps/desktop/src-tauri/src/storage/snapshots.rs`
- Modify: `apps/desktop/src-tauri/src/storage/mod.rs`
- Modify: `apps/desktop/src-tauri/src/commands/settings.rs`
- Modify: `apps/desktop/src-tauri/src/lib.rs`
- Modify: `apps/desktop/src-tauri/src/commands/runtime_snapshot.rs`

- [ ] **Step 1: Write failing Rust tests**

Add tests:

```rust
#[test]
fn adapter_run_retention_keeps_latest_configured_count() {
    // persist 7 sanitized adapter runs
    // call storage.enforce_adapter_run_retention(3)
    // expect only latest 3 run IDs remain
}

#[test]
fn diagnostic_retention_status_returns_counts_without_payloads() {
    // persist settings with snapshotRetentionCount 3 and debugRetentionEnabled false
    // persist snapshots and adapter runs
    // call get_diagnostic_retention_status_with_storage
    // expect counts, rawPayloadRetention == "blocked", no raw path or forbidden marker
}
```

- [ ] **Step 2: Run Red tests**

Run:

```bash
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test diagnostic_retention
```

Expected: fail because diagnostic retention storage/command APIs do not exist.

- [ ] **Step 3: Implement storage and command APIs**

Add:

```rust
pub struct DiagnosticRetentionStatus {
    pub debug_retention_enabled: bool,
    pub snapshot_retention_count: u64,
    pub retained_snapshots: u64,
    pub retained_adapter_runs: u64,
    pub adapter_run_retention_count: u64,
    pub raw_payload_retention: String,
}
```

Add `adapter_run_ids`, `adapter_run_count`, `runtime_snapshot_count`, `enforce_adapter_run_retention`, and `diagnostic_retention_status`.

Expose:

```rust
get_diagnostic_retention_status
get_diagnostic_retention_status_with_storage
```

- [ ] **Step 4: Enforce adapter-run retention after refresh**

After `persist_adapter_run_response`, load settings and call:

```rust
storage.enforce_adapter_run_retention(settings.snapshot_retention_count)
```

- [ ] **Step 5: Run Green Rust verification**

Run:

```bash
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test diagnostic_retention
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test runtime_snapshot_command
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test source_health_history
```

Expected: all pass.

### Task 3: Frontend Diagnostics Service and Settings UI

**Files:**
- Create: `apps/desktop/src/services/diagnosticsService.ts`
- Create: `apps/desktop/src/services/diagnosticsService.test.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.test.tsx`

- [ ] **Step 1: Write failing frontend tests**

Add service tests proving `get_diagnostic_retention_status` envelopes parse into:

```ts
{
  debugRetentionEnabled: false,
  snapshotRetentionCount: 25,
  retainedSnapshots: 2,
  retainedAdapterRuns: 3,
  adapterRunRetentionCount: 25,
  rawPayloadRetention: "blocked",
}
```

Add SettingsPanel test proving the UI renders:

```text
诊断保留
运行摘要 3 / 25
原始 payload 阻止
仅保留 sanitized summaries
```

- [ ] **Step 2: Run Red tests**

Run:

```bash
pnpm --filter @clawperch/desktop test -- --run diagnosticsService SettingsPanel
```

Expected: fail because diagnostics service/UI status block does not exist.

- [ ] **Step 3: Implement diagnostics service**

Create `diagnosticsService.ts` with IPC, browser fallback, memory fallback, envelope parser, and shape validation.

- [ ] **Step 4: Render Settings diagnostic block**

SettingsPanel should call the diagnostics service, show counts, and avoid raw provider details.

- [ ] **Step 5: Run Green frontend verification**

Run:

```bash
pnpm --filter @clawperch/desktop test -- --run diagnosticsService SettingsPanel settingsService
pnpm --filter @clawperch/desktop typecheck
```

Expected: all pass.

### Task 4: Phase 9 Verification Gate

**Files:**
- Create: `scripts/verify_phase9_diagnostic_retention_gate.py`
- Modify: `package.json`
- Modify: `README.md`

- [ ] **Step 1: Run Red gate**

Run:

```bash
python3 scripts/verify_phase9_diagnostic_retention_gate.py
```

Expected: fail because the script does not exist.

- [ ] **Step 2: Implement the gate and package script**

Add root script:

```json
"verify:phase9-diagnostics-gate": "python3 scripts/verify_phase9_diagnostic_retention_gate.py"
```

Gate commands:

```bash
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test diagnostic_retention
pnpm --filter @clawperch/desktop test -- --run diagnosticsService SettingsPanel
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --test command_broker
python3 scripts/verify_sensitive_markers.py
git diff --check
```

- [ ] **Step 3: Update README**

Document:

```bash
pnpm verify:phase9-diagnostics-gate
```

State that the gate does not enable logs ingestion, mutations, dangerous commands, broad scanner access, or raw payload persistence.

- [ ] **Step 4: Run Green gate**

Run:

```bash
python3 scripts/verify_phase9_diagnostic_retention_gate.py
pnpm verify:phase9-diagnostics-gate
```

Expected: both pass.

### Task 5: Full Verification and Handoff

**Files:**
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Run final verification**

Run:

```bash
cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml
cargo clippy --manifest-path apps/desktop/src-tauri/Cargo.toml -- -D warnings
pnpm test
pnpm typecheck
pnpm build
python3 -m pytest packages/runtime-adapter/py/tests -q
pnpm validate:runtime-fixtures
pnpm verify:phase9-diagnostics-gate
git diff --check
```

Expected: all pass.

- [ ] **Step 2: Update status docs**

Record:

- completed scope;
- Red evidence;
- Green evidence;
- unchanged blocked scope;
- next startup prompt.

- [ ] **Step 3: Commit with Chinese message**

Run:

```bash
git add docs/architecture/adr-0006-diagnostic-retention-release-gate.md docs/superpowers/specs/2026-07-26-clawperch-v5-diagnostic-retention-release-gate-design.md docs/superpowers/plans/2026-07-26-clawperch-v5-phase9-diagnostic-retention-release-gate.md apps/desktop/src-tauri apps/desktop/src scripts/verify_phase9_diagnostic_retention_gate.py package.json README.md tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "feat: 添加诊断保留发布门禁"
```

Expected: commit succeeds after verification.
