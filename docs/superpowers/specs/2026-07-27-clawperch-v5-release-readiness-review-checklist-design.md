# ClawPerch V5 Phase 20 Release Readiness Review Checklist Design

## 1. Goal

Add a static release-readiness review checklist so Settings can show the exact release evidence a reviewer should inspect before handoff, while keeping Phase 20 limited to checked-in metadata, offline generation, docs, and verification.

Phase 20 answers a narrow review question: "What sanitized evidence must be checked before calling the current build release-ready?"

## 2. Non-Goals

Phase 20 does not:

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

- `docs/release/clawperch-v5-safety-gate-index.json` records the current safety chain.
- `docs/release/clawperch-v5-release-readiness-history.json` records sanitized Phase 18 through Phase 8 history.
- `scripts/generate_phase18_release_readiness_metadata.py --include-history` generates Settings release-readiness metadata.
- Settings renders `发布就绪`, `安全门禁链`, `高风险范围保持阻止`, `脱敏状态`, and `发布历史` as static read-only content.
- Phase 18 base check must stay independent from Phase 19 and Phase 20 optional metadata.
- Phase 19 history check must stay independent from Phase 20 optional metadata.

## 4. Review Checklist Contract

Create `docs/release/clawperch-v5-release-readiness-review.json`:

```json
{
  "schemaVersion": "clawperch.release-readiness-review.v1",
  "generatedFrom": [
    "docs/release/clawperch-v5-safety-gate-index.json",
    "docs/release/clawperch-v5-release-readiness-history.json"
  ],
  "updatedAt": "2026-07-27",
  "items": [
    {
      "id": "current-gate-chain",
      "label": "确认当前安全门禁链仍然同步",
      "category": "gate-chain",
      "evidenceCommand": "pnpm verify:phase19-release-readiness-history-gate",
      "requiredStatus": "passed"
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

The final implementation uses five checklist items:

1. `current-gate-chain` validates the latest release-readiness gate.
2. `metadata-sync` validates generated Settings metadata drift.
3. `history-snapshot` validates sanitized history entries.
4. `blocked-scope-review` validates high-risk scopes stay blocked.
5. `handoff-freshness` validates status and startup prompt freshness.

## 5. Settings Metadata Contract

Extend generated `releaseReadiness.ts` with:

- `reviewSchemaVersion`;
- `reviewUpdatedAt`;
- `reviewCountLabel`;
- `reviewItems`.

Each `reviewItems` entry contains:

- `id`;
- `label`;
- `category`;
- `evidenceCommand`;
- `requiredStatus`.

Settings renders a read-only section labeled `发布核对清单` inside the existing `发布就绪` panel. It must not add buttons, IPC calls, runtime file reads, shell execution, or gate-running actions.

## 6. Verification Gate

Add `scripts/verify_phase20_release_readiness_review_checklist.py` and root script `pnpm verify:phase20-release-readiness-review-gate`.

The verifier must:

1. require ADR 0017, this spec, the implementation plan, review JSON, generator, generated metadata, tests, README, task docs, Phase 19 verifier, and Phase 18 verifier;
2. validate review schema version, item order, required item ids, evidence command labels, `passed` required status, blocked scopes, and redaction flags;
3. reject forbidden raw markers such as private paths, raw provider payloads, prompts, logs, scanner contents, adapter stdout/stderr, secrets, and CI artifact upload;
4. run the Phase 20 focused frontend tests;
5. run the generator `--include-history --include-review --check`;
6. run upstream `pnpm verify:phase19-release-readiness-history-gate`;
7. run `git diff --check`;
8. confirm Phase 18 and Phase 19 gates do not depend on Phase 20.

## 7. Red Test Requirements

Before implementation:

- `releaseReadiness.test.ts` must expect `reviewSchemaVersion`, `reviewCountLabel`, and ordered review item ids.
- `SettingsPanel.test.tsx` must expect `发布核对清单`, representative review items, and no `运行核对门禁` action.
- `scripts/tests/test_phase20_release_readiness_review_checklist.py` must call the future Phase 20 verifier.

Expected Red result: frontend tests fail because generated review fields and UI are missing, and pytest fails because `scripts/verify_phase20_release_readiness_review_checklist.py` does not exist.

## 8. Self-Review

- Scope is static metadata, docs, and verification only.
- No Tauri command, source provider, Command Broker, scanner, retention, CI artifact, or runtime behavior changes are required.
- The checklist stores sanitized review labels and `pnpm verify:*` command labels only.
- Phase 20 depends on Phase 19, but Phase 18 and Phase 19 must not depend on Phase 20.
