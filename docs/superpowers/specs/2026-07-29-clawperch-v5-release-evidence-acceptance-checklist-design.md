# ClawPerch V5 Phase 30 Release Evidence Acceptance Checklist Design

## 1. Goal

Add a static release evidence acceptance checklist so Settings can show how reviewers should accept or stop each Phase 29 evidence coverage row without adding runtime access, exports, archives, uploads, external links, local file-open behavior, or review-state persistence.

Phase 30 answers a narrow review question: "For each evidence coverage row, what sanitized criteria must be true, and which sanitized trigger should stop release review?"

## 2. Non-Goals

Phase 30 does not:

- add runtime source ingestion or provider reads;
- enable logs ingestion;
- enable `local-guarded` mutations;
- enable dangerous commands;
- expand Local Scanner access;
- add retention behavior beyond Phase 11;
- persist raw provider payloads or raw command output;
- upload CI artifacts;
- export files or create archives;
- open external links or local files from the UI;
- run gates from the Settings UI;
- collect reviewer decisions or acceptance state.

## 3. Current State

- `docs/release/clawperch-v5-release-evidence-catalog.json` records six safe evidence catalog entries.
- `docs/release/clawperch-v5-release-evidence-coverage-matrix.json` records six evidence coverage rows.
- `scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix` generates the current full Settings release-readiness metadata.
- Phase 18 through Phase 29 checks must stay independent from Phase 30 optional metadata.

## 4. Acceptance Checklist Contract

Create `docs/release/clawperch-v5-release-evidence-acceptance-checklist.json`:

```json
{
  "schemaVersion": "clawperch.release-evidence-acceptance-checklist.v1",
  "generatedFrom": [
    "docs/release/clawperch-v5-safety-gate-index.json",
    "docs/release/clawperch-v5-release-evidence-catalog.json",
    "docs/release/clawperch-v5-release-evidence-coverage-matrix.json"
  ],
  "updatedAt": "2026-07-29",
  "items": [
    {
      "id": "runtime-evidence-acceptance",
      "label": "Runtime evidence acceptance",
      "coverageMatrixItemId": "runtime-boundary-coverage",
      "acceptanceCriteria": [
        "Fixture mode evidence is current and deterministic.",
        "Real provider evidence confirms disabled-by-default behavior."
      ],
      "rejectionTriggers": [
        "Any checked-in evidence implies a runtime source read from Settings."
      ],
      "evidenceCommands": [
        "pnpm verify:phase29-release-evidence-coverage-matrix-gate",
        "pnpm verify:phase8-release-gate"
      ]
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

The final implementation uses six ordered acceptance entries:

1. `runtime-evidence-acceptance` maps to `runtime-boundary-coverage`.
2. `scanner-evidence-acceptance` maps to `scanner-boundary-coverage`.
3. `command-evidence-acceptance` maps to `command-boundary-coverage`.
4. `privacy-evidence-acceptance` maps to `privacy-redaction-coverage`.
5. `artifact-evidence-acceptance` maps to `artifact-boundary-coverage`.
6. `handoff-evidence-acceptance` maps to `handoff-coverage`.

Each item stores only an id, label, coverage matrix item id, sanitized acceptance criteria, sanitized rejection triggers, and `pnpm verify:*` command labels.

## 5. Settings Metadata Contract

Extend generated `releaseReadiness.ts` with:

- `acceptanceChecklistSchemaVersion`;
- `acceptanceChecklistUpdatedAt`;
- `acceptanceChecklistCountLabel`;
- `acceptanceChecklistItems`.

Each `acceptanceChecklistItems` entry contains:

- `id`;
- `label`;
- `coverageMatrixItemId`;
- `acceptanceCriteria`;
- `rejectionTriggers`;
- `evidenceCommands`.

Settings renders a read-only section labeled `发布证据验收清单` inside the existing `发布就绪` panel. It must not add buttons, IPC calls, runtime file reads, shell execution, file export, archive creation, upload behavior, retention changes, external links, local file open behavior, gate-running actions, or review-state persistence.

## 6. Verification Gate

Add `scripts/verify_phase30_release_evidence_acceptance_checklist.py` and root script `pnpm verify:phase30-release-evidence-acceptance-checklist-gate`.

The verifier must:

1. require ADR 0027, this spec, the implementation plan, acceptance checklist JSON, generator, generated metadata, tests, README, task docs, Phase 29 verifier, Phase 28 verifier, and upstream release metadata files;
2. validate checklist schema version, generatedFrom, item order, required ids, labels, coverage matrix item references, sanitized acceptance criteria, sanitized rejection triggers, `pnpm verify:*` gate labels, blocked scopes, and redaction flags;
3. reject forbidden raw markers such as private paths, raw provider payloads, prompts, logs, scanner contents, adapter stdout/stderr, secrets, CI artifact upload, file export, archive creation, external-link behavior, local file-open behavior, and review-state persistence;
4. run the Phase 30 focused frontend tests;
5. run the generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --check`;
6. run upstream `pnpm verify:phase29-release-evidence-coverage-matrix-gate`;
7. run `git diff --check`;
8. confirm Phase 18 through Phase 29 gates do not depend on Phase 30.

## 7. Red Test Requirements

Before implementation:

- `releaseReadiness.test.ts` must expect `acceptanceChecklistSchemaVersion`, `acceptanceChecklistCountLabel`, and ordered acceptance checklist item ids.
- `SettingsPanel.test.tsx` must expect `发布证据验收清单`, representative acceptance labels, and no `导出验收清单` or `记录验收结果` action.
- `scripts/tests/test_phase30_release_evidence_acceptance_checklist.py` must call the future Phase 30 verifier.

Expected Red result: frontend tests fail because generated acceptance checklist fields and UI are missing, and pytest fails because `scripts/verify_phase30_release_evidence_acceptance_checklist.py` does not exist.

## 8. Self-Review

- Scope is static metadata, docs, and verification only.
- No Tauri command, source provider, Command Broker, scanner, retention, CI artifact, export, archive, external-link, file-open, review-state persistence, or runtime behavior changes are required.
- The checklist stores sanitized labels, coverage matrix item ids, acceptance criteria, rejection triggers, and `pnpm verify:*` command labels only.
- Phase 30 depends on Phase 29, but Phase 18 through Phase 29 must not depend on Phase 30.
