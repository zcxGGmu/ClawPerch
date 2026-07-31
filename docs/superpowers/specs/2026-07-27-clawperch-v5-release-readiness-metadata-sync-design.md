# ClawPerch V5 Phase 18 Release Readiness Metadata Sync Design

> Status: Phase 18 post-MVP release-readiness hardening spec
> Scope: offline static metadata generation and verification only
> Startup evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `42b6c7f docs: 刷新 Phase 17 续跑状态与习惯`.

## 1. Goal

Phase 18 makes the Phase 17 Settings release-readiness metadata reproducible from the checked-in Phase 16 safety gate index.

Expected behavior:

- `releaseReadiness.ts` contains a generated provenance marker;
- Settings shows the generated sync marker `静态同步版本 clawperch.release-readiness.generated.v1`;
- the generated metadata uses the gate order, command labels, blocked scopes, redaction flags, schema version, and `updatedAt` value from `docs/release/clawperch-v5-safety-gate-index.json`;
- a local `--check` mode fails when `releaseReadiness.ts` drifts from generator output;
- the Phase 18 gate calls the Phase 17 gate as upstream evidence;
- no app runtime behavior changes.

## 2. Non-Goals

Phase 18 does not add:

- runtime adapter behavior;
- Tauri command or IPC behavior;
- real-source provider reads;
- local scanner reach;
- command broker behavior;
- diagnostic retention settings or cleanup behavior;
- logs ingestion;
- `local-guarded` mutations;
- dangerous command execution;
- broad scanner access;
- new retention behavior;
- raw provider payload persistence;
- raw command output retention;
- CI artifact upload.

## 3. Current State

Phase 17 added:

- ADR 0014;
- `apps/desktop/src/features/settings/releaseReadiness.ts`;
- Settings rendering for `发布就绪`;
- `scripts/verify_phase17_release_readiness_panel.py`;
- root `pnpm verify:phase17-release-readiness-gate`.

The current static metadata is correct, but it is hand-written. The same gate chain now appears in the safety gate index, Settings metadata, README, task handoff docs, and verifier token lists.

## 4. Sync Contract

Create:

```text
scripts/generate_phase18_release_readiness_metadata.py
```

The generator reads:

```text
docs/release/clawperch-v5-safety-gate-index.json
```

It writes deterministic TypeScript to:

```text
apps/desktop/src/features/settings/releaseReadiness.ts
```

The generated module exports the existing `releaseReadiness` object plus these sync fields:

- `sourceSchemaVersion`;
- `sourceUpdatedAt`;
- `generatedBy`;
- `syncModeLabel`.

`syncModeLabel` is rendered by `SettingsPanel`.

The generator owns display labels for known gate IDs and public blocked-scope labels. The safety gate index remains the source for ordering, phase numbers, command labels, blocked status, redaction booleans, schema version, and source update date.

## 5. Runtime Boundary

The generated metadata remains static frontend source.

`SettingsPanel` must not:

- read the safety gate index at runtime;
- import `node:fs`, `fs/promises`, `child_process`, Python, or Tauri APIs;
- call `invoke`;
- expose a button for running gates;
- upload artifacts;
- enable providers, scanner access, commands, or retention behavior.

## 6. Red Test Requirements

Start Phase 18 with Red tests before implementation:

- add `releaseReadiness.test.ts` expecting generated sync metadata fields and deterministic values;
- extend `SettingsPanel.test.tsx` to expect the generated sync marker;
- add `scripts/tests/test_phase18_release_readiness_metadata_sync.py` that runs the future Phase 18 verifier;
- run the focused frontend tests and confirm failure because generated sync fields are missing;
- run the Phase 18 pytest and confirm failure because `scripts/verify_phase18_release_readiness_metadata_sync.py` does not exist.

## 7. Verification Gate

Final Phase 18 verification must include:

```text
pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel
python3 -m pytest scripts/tests/test_phase18_release_readiness_metadata_sync.py -q
python3 scripts/generate_phase18_release_readiness_metadata.py --check
pnpm verify:phase18-release-readiness-sync-gate
pnpm verify:phase17-release-readiness-gate
pnpm verify:phase16-safety-index-gate
pnpm verify:phase15-safety-handoff-gate
pnpm verify:phase14-safety-chain-gate
pnpm verify:phase13-ci-safety-refresh-gate
pnpm verify:phase12-safety-manifest-gate
pnpm verify:phase11-age-retention-gate
pnpm verify:phase10-ci-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
pnpm --filter @clawperch/desktop typecheck
python3 -m py_compile scripts/generate_phase18_release_readiness_metadata.py scripts/verify_phase18_release_readiness_metadata_sync.py scripts/tests/test_phase18_release_readiness_metadata_sync.py
git diff --check
```

## 8. Self-Review

- Scope check: Phase 18 only adds offline generation, static metadata fields, tests, and verification.
- Boundary check: Phase 18 does not change Tauri, React services, Runtime Snapshot, adapter, source provider, scanner, command broker, SQLite retention, or CI artifact behavior.
- Circularity check: Phase 18 may call Phase 17 as upstream verification, but Phase 17 must not require Phase 18.
- Privacy check: generated metadata contains command labels and blocked-scope status only, with no raw command output, local paths, prompts, logs, scanner file contents, adapter stdout/stderr, or raw provider payloads.
- Determinism check: generator output must be stable across repeated runs.
