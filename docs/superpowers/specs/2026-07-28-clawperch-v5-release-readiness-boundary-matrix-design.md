# ClawPerch V5 Phase 21 Release Readiness Boundary Matrix Design

## 1. Goal

Add a static release-readiness boundary matrix so Settings can show the allowed and blocked operating boundaries that must remain true before any higher-risk post-MVP work resumes.

Phase 21 answers a narrow review question: "Which safety boundaries are still explicitly allowed or blocked in this build?"

## 2. Non-Goals

Phase 21 does not:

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

- `docs/release/clawperch-v5-safety-gate-index.json` records the current safety chain and blocked scopes.
- `docs/release/clawperch-v5-release-readiness-history.json` records sanitized Phase 18 through Phase 8 history.
- `docs/release/clawperch-v5-release-readiness-review.json` records the Phase 20 review checklist.
- `scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review` generates the full Settings release-readiness metadata.
- Settings renders `发布就绪`, `安全门禁链`, `高风险范围保持阻止`, `脱敏状态`, `发布历史`, and `发布核对清单` as static read-only content.
- Phase 18 base check, Phase 19 history check, and Phase 20 review check must stay independent from Phase 21 optional metadata.

## 4. Boundary Matrix Contract

Create `docs/release/clawperch-v5-release-readiness-boundary-matrix.json`:

```json
{
  "schemaVersion": "clawperch.release-readiness-boundary-matrix.v1",
  "generatedFrom": [
    "docs/release/clawperch-v5-safety-gate-index.json",
    "docs/release/clawperch-v5-release-readiness-history.json",
    "docs/release/clawperch-v5-release-readiness-review.json"
  ],
  "updatedAt": "2026-07-28",
  "items": [
    {
      "id": "fixture-determinism",
      "label": "Fixture mode deterministic",
      "allowedState": "checked-in fixture metadata only",
      "blockedState": "real providers disabled by default",
      "evidenceCommand": "pnpm verify:phase8-release-gate"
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

The final implementation uses six boundary items:

1. `fixture-determinism` confirms fixture mode stays deterministic and real providers remain disabled by default.
2. `local-scanner-boundary` confirms Local Scanner remains allowlist-only and metadata/summaries-only.
3. `command-broker-boundary` confirms dangerous commands stay blocked by the Command Broker boundary.
4. `raw-payload-boundary` confirms raw provider payloads and raw command output are not retained.
5. `release-metadata-boundary` confirms release readiness remains static checked-in metadata and inert Settings rendering.
6. `ci-artifact-boundary` confirms CI artifact upload remains blocked.

Each item stores only safe labels and `pnpm verify:*` command labels.

## 5. Settings Metadata Contract

Extend generated `releaseReadiness.ts` with:

- `boundarySchemaVersion`;
- `boundaryUpdatedAt`;
- `boundaryCountLabel`;
- `boundaryItems`.

Each `boundaryItems` entry contains:

- `id`;
- `label`;
- `allowedState`;
- `blockedState`;
- `evidenceCommand`.

Settings renders a read-only section labeled `发布边界矩阵` inside the existing `发布就绪` panel. It must not add buttons, IPC calls, runtime file reads, shell execution, or gate-running actions.

## 6. Verification Gate

Add `scripts/verify_phase21_release_readiness_boundary_matrix.py` and root script `pnpm verify:phase21-release-boundary-matrix-gate`.

The verifier must:

1. require ADR 0018, this spec, the implementation plan, boundary matrix JSON, generator, generated metadata, tests, README, task docs, Phase 20 verifier, Phase 19 verifier, and Phase 18 verifier;
2. validate boundary schema version, item order, required item ids, `pnpm verify:*` evidence command labels, blocked scopes, and redaction flags;
3. reject forbidden raw markers such as private paths, raw provider payloads, prompts, logs, scanner contents, adapter stdout/stderr, secrets, and CI artifact upload;
4. run the Phase 21 focused frontend tests;
5. run the generator `--include-history --include-review --include-boundary --check`;
6. run upstream `pnpm verify:phase20-release-readiness-review-gate`;
7. run `git diff --check`;
8. confirm Phase 18, Phase 19, and Phase 20 gates do not depend on Phase 21.

## 7. Red Test Requirements

Before implementation:

- `releaseReadiness.test.ts` must expect `boundarySchemaVersion`, `boundaryCountLabel`, and ordered boundary item ids.
- `SettingsPanel.test.tsx` must expect `发布边界矩阵`, representative boundary labels, and no `运行边界门禁` action.
- `scripts/tests/test_phase21_release_readiness_boundary_matrix.py` must call the future Phase 21 verifier.

Expected Red result: frontend tests fail because generated boundary fields and UI are missing, and pytest fails because `scripts/verify_phase21_release_readiness_boundary_matrix.py` does not exist.

## 8. Self-Review

- Scope is static metadata, docs, and verification only.
- No Tauri command, source provider, Command Broker, scanner, retention, CI artifact, or runtime behavior changes are required.
- The matrix stores sanitized boundary labels and `pnpm verify:*` command labels only.
- Phase 21 depends on Phase 20, but Phase 18, Phase 19, and Phase 20 must not depend on Phase 21.
