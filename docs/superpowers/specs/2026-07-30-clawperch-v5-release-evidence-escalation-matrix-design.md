# ClawPerch V5 Phase 32 Release Evidence Escalation Matrix Design

## 1. Goal

Add a static release evidence escalation matrix so Settings can show the safe response when a Phase 31 review sequence stop condition is hit, without adding runtime access, exports, archives, uploads, external links, local file-open behavior, or review-state persistence.

Phase 32 answers a narrow review question: "If this sanitized review step must stop, what bounded response should happen next before anyone continues?"

## 2. Non-Goals

Phase 32 does not:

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
- collect reviewer decisions, progress, tickets, signoff, or review state.

## 3. Current State

- `docs/release/clawperch-v5-release-evidence-review-sequence.json` records six ordered safe review sequence entries.
- `scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence` generates the current full Settings release-readiness metadata.
- Phase 18 through Phase 31 checks must stay independent from Phase 32 optional metadata.

## 4. Escalation Matrix Contract

Create `docs/release/clawperch-v5-release-evidence-escalation-matrix.json`:

```json
{
  "schemaVersion": "clawperch.release-evidence-escalation-matrix.v1",
  "generatedFrom": [
    "docs/release/clawperch-v5-safety-gate-index.json",
    "docs/release/clawperch-v5-release-evidence-review-sequence.json"
  ],
  "updatedAt": "2026-07-30",
  "items": [
    {
      "id": "runtime-evidence-escalation",
      "label": "Runtime evidence escalation",
      "reviewSequenceItemId": "runtime-evidence-review",
      "escalationOrder": 1,
      "escalationTrigger": "Runtime review stop condition is present in static evidence.",
      "safeResponse": "Pause evidence review and re-run the bounded release evidence gates before continuing.",
      "evidenceCommands": [
        "pnpm verify:phase32-release-evidence-escalation-matrix-gate",
        "pnpm verify:phase31-release-evidence-review-sequence-gate"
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

The final implementation uses six ordered escalation entries:

1. `runtime-evidence-escalation` maps to `runtime-evidence-review`.
2. `scanner-evidence-escalation` maps to `scanner-evidence-review`.
3. `command-evidence-escalation` maps to `command-evidence-review`.
4. `privacy-evidence-escalation` maps to `privacy-evidence-review`.
5. `artifact-evidence-escalation` maps to `artifact-evidence-review`.
6. `handoff-evidence-escalation` maps to `handoff-evidence-review`.

Each item stores only an id, label, review sequence item id, escalation order, sanitized trigger text, sanitized response text, and `pnpm verify:*` command labels.

## 5. Settings Metadata Contract

Extend generated `releaseReadiness.ts` with:

- `escalationMatrixSchemaVersion`;
- `escalationMatrixUpdatedAt`;
- `escalationMatrixCountLabel`;
- `escalationMatrixItems`.

Each `escalationMatrixItems` entry contains:

- `id`;
- `label`;
- `reviewSequenceItemId`;
- `escalationOrder`;
- `escalationTrigger`;
- `safeResponse`;
- `evidenceCommands`.

Settings renders a read-only section labeled `发布证据升级矩阵` inside the existing `发布就绪` panel. It must not add buttons, IPC calls, runtime file reads, shell execution, file export, archive creation, upload behavior, retention changes, external links, local file-open behavior, gate-running actions, or review-state persistence.

## 6. Verification Gate

Add `scripts/verify_phase32_release_evidence_escalation_matrix.py` and root script `pnpm verify:phase32-release-evidence-escalation-matrix-gate`.

The verifier must:

1. require ADR 0029, this spec, the implementation plan, escalation matrix JSON, generator, generated metadata, tests, README, task docs, Phase 31 verifier, Phase 30 verifier, and upstream release metadata files;
2. validate escalation matrix schema version, generatedFrom, item order, numeric escalation order, required ids, labels, review sequence item references, sanitized trigger text, sanitized safe response text, `pnpm verify:*` gate labels, blocked scopes, and redaction flags;
3. reject forbidden raw markers such as private paths, raw provider payloads, prompts, logs, scanner contents, adapter stdout/stderr, secrets, CI artifact upload, file export, archive creation, external-link behavior, local file-open behavior, and review-state persistence;
4. run the Phase 32 focused frontend tests;
5. run the generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --check`;
6. run upstream `pnpm verify:phase31-release-evidence-review-sequence-gate`;
7. run `git diff --check`;
8. confirm Phase 18 through Phase 31 gates do not depend on Phase 32.

## 7. Red Test Requirements

Before implementation:

- `releaseReadiness.test.ts` must expect `escalationMatrixSchemaVersion`, `escalationMatrixCountLabel`, and ordered escalation matrix item ids.
- `SettingsPanel.test.tsx` must expect `发布证据升级矩阵`, representative escalation labels, and no `导出升级矩阵`, `运行升级矩阵门禁`, or `记录升级状态` action.
- `scripts/tests/test_phase32_release_evidence_escalation_matrix.py` must call the future Phase 32 verifier.

Expected Red result: frontend tests fail because generated escalation matrix fields and UI are missing, and pytest fails because `scripts/verify_phase32_release_evidence_escalation_matrix.py` does not exist.

## 8. Self-Review

- Scope is static metadata, docs, and verification only.
- No Tauri command, source provider, Command Broker, scanner, retention, CI artifact, export, archive, external-link, file-open, review-state persistence, or runtime behavior changes are required.
- The matrix stores sanitized labels, review sequence item ids, numeric order, trigger text, response text, and `pnpm verify:*` command labels only.
- Phase 32 depends on Phase 31, but Phase 18 through Phase 31 must not depend on Phase 32.
