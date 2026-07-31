# ClawPerch V5 Phase 19 Release Readiness History Snapshot Design

## 1. Goal

Add a sanitized release-readiness history snapshot so the Settings release-readiness panel can show how the current safety chain was built, while keeping Phase 19 limited to static checked-in metadata, docs, and verification.

Phase 19 answers a narrow audit question: "Which release-hardening phases produced this readiness state, and what gate proves each one?"

## 2. Non-Goals

Phase 19 does not:

- add runtime source ingestion or provider reads;
- enable logs ingestion;
- enable `local-guarded` mutations;
- enable dangerous commands;
- expand Local Scanner access;
- add retention behavior beyond Phase 11;
- persist raw provider payloads or raw command output;
- upload CI artifacts;
- run gates from the Settings UI.

## 3. Current State

- `docs/release/clawperch-v5-safety-gate-index.json` is the current safety-chain source of truth.
- `scripts/generate_phase18_release_readiness_metadata.py --include-history` generates `releaseReadiness.ts` from the safety-gate index plus the Phase 19 history snapshot.
- `SettingsPanel` renders current gate commands, blocked scopes, and redaction flags as inert read-only UI.
- Phase 18 verifier checks base generated metadata sync and must not require the optional Phase 19 release-readiness history contract.

## 4. History Snapshot Contract

Create `docs/release/clawperch-v5-release-readiness-history.json`:

```json
{
  "schemaVersion": "clawperch.release-readiness-history.v1",
  "generatedFrom": "docs/release/clawperch-v5-safety-gate-index.json",
  "updatedAt": "2026-07-27",
  "entries": [
    {
      "phase": 18,
      "label": "Phase 18 / Release readiness metadata sync",
      "category": "static-metadata-sync",
      "checkpoint": "222c145 feat: 同步 Phase 18 发布就绪元数据",
      "gateCommand": "pnpm verify:phase18-release-readiness-sync-gate",
      "status": "complete"
    }
  ],
  "blockedScopes": {
    "logsIngestion": "blocked",
    "localGuardedMutations": "blocked",
    "dangerousCommands": "blocked",
    "broadScannerAccess": "blocked",
    "newRetentionBehavior": "blocked",
    "rawProviderPayloadPersistence": "blocked",
    "rawCommandOutputRetention": "blocked",
    "ciArtifactUpload": "blocked"
  },
  "redaction": {
    "rawCommandOutputRetained": false,
    "rawProviderPayloadRetained": false,
    "localPathsRetained": false,
    "promptsRetained": false,
    "logsRetained": false,
    "adapterStdoutStderrRetained": false,
    "scannerFileContentsRetained": false
  }
}
```

Entries must be ordered newest to oldest and cover Phase 18 through Phase 8. The snapshot intentionally stores only sanitized labels and existing `pnpm verify:*` gate commands.

## 5. Settings Metadata Contract

Extend generated `releaseReadiness.ts` with:

- `historySchemaVersion`;
- `historyUpdatedAt`;
- `historyCountLabel`;
- `historyEntries`.

Each `historyEntries` item contains:

- `phase`;
- `label`;
- `category`;
- `checkpoint`;
- `gateCommand`;
- `status`.

Settings renders a read-only section labeled `发布历史` inside the existing `发布就绪` panel. It must not add buttons or IPC calls.

## 6. Verification Gate

Add `scripts/verify_phase19_release_readiness_history_snapshot.py` and root script `pnpm verify:phase19-release-readiness-history-gate`.

The verifier must:

1. require ADR 0016, this spec, the implementation plan, history JSON, generator, generated metadata, tests, README, task docs, and Phase 18 verifier;
2. validate history schema version, entry order, required phases 18 through 8, required gate commands, complete statuses, blocked scopes, and redaction flags;
3. reject forbidden raw markers such as private paths, raw provider payloads, prompts, logs, scanner contents, adapter stdout/stderr, secrets, and CI artifact upload;
4. run the Phase 19 focused frontend tests;
5. run the history generator `--check`;
6. run upstream `pnpm verify:phase18-release-readiness-sync-gate`;
7. run `git diff --check`;
8. confirm Phase 18 verifier does not depend on Phase 19.

## 7. Red Test Requirements

Before implementation:

- `releaseReadiness.test.ts` must expect the new history provenance and ordered history entries.
- `SettingsPanel.test.tsx` must expect the `发布历史` section and no `运行历史门禁` action.
- `scripts/tests/test_phase19_release_readiness_history_snapshot.py` must call the future Phase 19 verifier.

Expected Red result: frontend tests fail because generated history fields and UI are missing, and pytest fails because `scripts/verify_phase19_release_readiness_history_snapshot.py` does not exist.

## 8. Self-Review

- Scope is static metadata, docs, and verification only.
- No Tauri command, source provider, Command Broker, scanner, retention, CI artifact, or runtime behavior changes are required.
- The history snapshot stores sanitized release labels and `pnpm verify:*` commands only.
- Phase 19 depends on Phase 18, but Phase 18 must not depend on Phase 19.
