# ClawPerch V5 Phase 17 Settings Release Readiness Panel Design

> Status: Phase 17 post-MVP release-readiness UX spec
> Scope: Settings UI static release-readiness metadata only
> Startup evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `a088b49 docs: 记录 Phase 16 安全门禁索引状态`.

## 1. Goal

Phase 17 adds a read-only Settings panel that makes the current release-readiness boundary visible inside the desktop app without adding any runtime capability.

The expected behavior is:

- Settings shows `发布就绪`;
- the panel identifies the latest safety index as Phase 16 and counts 9 indexed gates;
- safe package-command labels for Phase 16 through Phase 8 are visible;
- high-risk scopes remain explicitly blocked;
- redaction flags show raw output and payload classes are not retained;
- the panel contains no button or control that runs gates, reads files, calls IPC, enables providers, mutates local runtime state, or uploads artifacts.

## 2. Non-Goals

Phase 17 does not add:

- runtime adapter behavior;
- Tauri command or IPC behavior;
- real-source provider reads;
- local scanner reach;
- command broker behavior;
- diagnostic retention settings or cleanup behavior;
- logs ingestion;
- local-guarded mutations;
- dangerous command execution;
- broad scanner access;
- new retention behavior;
- raw provider payload persistence;
- raw command output retention;
- CI artifact upload.

## 3. Current State

Phase 16 completed:

- ADR 0013;
- `docs/release/clawperch-v5-safety-gate-index.json`;
- `scripts/verify_phase16_safety_gate_index.py`;
- root `pnpm verify:phase16-safety-index-gate`;
- README and handoff documentation for the Phase 16/15/14/13/12/11/10/9/8 safety chain.

Settings currently renders local settings, diagnostic retention, and source configuration. It does not expose release-readiness status.

## 4. UI Contract

Create a static frontend metadata module:

```text
apps/desktop/src/features/settings/releaseReadiness.ts
```

The module exports:

- `releaseReadinessSummary`: title, body, latest phase, indexed gate count, and source label;
- `releaseReadinessGates`: Phase 16 through Phase 8 gate labels and safe package-command labels;
- `releaseReadinessBlockedScopes`: blocked high-risk scope labels;
- `releaseReadinessRedactionFlags`: raw-output and payload classes with retained status `false`.

`SettingsPanel` renders this data in a read-only section after diagnostic retention and before source configuration.

The section must use static checked-in data only. It must not import from outside `apps/desktop/src`, call `createSettingsService`, call `createSourceConfigService`, call `createDiagnosticsService`, call Tauri `invoke`, run subprocesses, read local files, or write artifacts.

## 5. Red Test Requirements

Start Phase 17 with Red tests before implementation:

- add a SettingsPanel test that expects the `发布就绪` section, 9 indexed gates, Phase 16 latest gate, Phase 8 read-only gate, blocked scopes, redaction flags, and no `运行安全门禁` action;
- add `scripts/tests/test_phase17_release_readiness_panel.py` that runs the future Phase 17 verifier;
- run the focused SettingsPanel test and confirm it fails because the panel does not exist;
- run the Phase 17 pytest and confirm it fails because `scripts/verify_phase17_release_readiness_panel.py` does not exist.

Only after those Red failures should the metadata module, Settings UI, verifier, package script, README section, and status docs be implemented.

## 6. Verification Gate

Final Phase 17 verification must include:

```text
pnpm --filter @clawperch/desktop test -- --run SettingsPanel
python3 -m pytest scripts/tests/test_phase17_release_readiness_panel.py -q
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
git diff --check
```

## 7. Self-Review

- Scope check: Phase 17 only adds read-only Settings UI and static metadata.
- Boundary check: Phase 17 does not change Tauri, React services, Runtime Snapshot, adapter, source provider, scanner, command broker, SQLite retention, or CI artifact behavior.
- Circularity check: Phase 17 may call Phase 16 as upstream verification, but Phase 16 must not depend on Phase 17.
- Privacy check: the UI shows safe command labels and blocked-scope metadata only, with no raw output, local paths, prompts, logs, scanner file contents, adapter stdout/stderr, or provider payloads.
- Verification check: Red SettingsPanel and pytest failures must happen before implementation.
