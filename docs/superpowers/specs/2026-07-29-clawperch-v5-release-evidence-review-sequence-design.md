# ClawPerch V5 Phase 31 Release Evidence Review Sequence Design

## 1. Goal

Add a static release evidence review sequence so Settings can show the safe order for reviewing Phase 30 acceptance checklist rows without adding runtime access, exports, archives, uploads, external links, local file-open behavior, or review-state persistence.

Phase 31 answers a narrow review question: "Which sanitized acceptance row should be reviewed first, and what safe stop condition should halt the review before moving on?"

## 2. Non-Goals

Phase 31 does not:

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
- collect reviewer decisions, progress, or review state.

## 3. Current State

- `docs/release/clawperch-v5-release-evidence-acceptance-checklist.json` records six safe acceptance checklist entries.
- `scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist` generates the current full Settings release-readiness metadata.
- Phase 18 through Phase 30 checks must stay independent from Phase 31 optional metadata.

## 4. Review Sequence Contract

Create `docs/release/clawperch-v5-release-evidence-review-sequence.json`:

```json
{
  "schemaVersion": "clawperch.release-evidence-review-sequence.v1",
  "generatedFrom": [
    "docs/release/clawperch-v5-safety-gate-index.json",
    "docs/release/clawperch-v5-release-evidence-acceptance-checklist.json"
  ],
  "updatedAt": "2026-07-29",
  "items": [
    {
      "id": "runtime-evidence-review",
      "label": "Runtime evidence review",
      "acceptanceChecklistItemId": "runtime-evidence-acceptance",
      "reviewOrder": 1,
      "reviewAction": "Confirm runtime evidence before reviewing other release evidence.",
      "stopCondition": "Stop if Settings evidence implies runtime source reads or provider enablement.",
      "evidenceCommands": [
        "pnpm verify:phase31-release-evidence-review-sequence-gate",
        "pnpm verify:phase30-release-evidence-acceptance-checklist-gate"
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

The final implementation uses six ordered review sequence entries:

1. `runtime-evidence-review` maps to `runtime-evidence-acceptance`.
2. `scanner-evidence-review` maps to `scanner-evidence-acceptance`.
3. `command-evidence-review` maps to `command-evidence-acceptance`.
4. `privacy-evidence-review` maps to `privacy-evidence-acceptance`.
5. `artifact-evidence-review` maps to `artifact-evidence-acceptance`.
6. `handoff-evidence-review` maps to `handoff-evidence-acceptance`.

Each item stores only an id, label, acceptance checklist item id, review order, sanitized action text, sanitized stop condition text, and `pnpm verify:*` command labels.

## 5. Settings Metadata Contract

Extend generated `releaseReadiness.ts` with:

- `reviewSequenceSchemaVersion`;
- `reviewSequenceUpdatedAt`;
- `reviewSequenceCountLabel`;
- `reviewSequenceItems`.

Each `reviewSequenceItems` entry contains:

- `id`;
- `label`;
- `acceptanceChecklistItemId`;
- `reviewOrder`;
- `reviewAction`;
- `stopCondition`;
- `evidenceCommands`.

Settings renders a read-only section labeled `发布证据评审顺序` inside the existing `发布就绪` panel. It must not add buttons, IPC calls, runtime file reads, shell execution, file export, archive creation, upload behavior, retention changes, external links, local file open behavior, gate-running actions, or review-state persistence.

## 6. Verification Gate

Add `scripts/verify_phase31_release_evidence_review_sequence.py` and root script `pnpm verify:phase31-release-evidence-review-sequence-gate`.

The verifier must:

1. require ADR 0028, this spec, the implementation plan, review sequence JSON, generator, generated metadata, tests, README, task docs, Phase 30 verifier, Phase 29 verifier, and upstream release metadata files;
2. validate review sequence schema version, generatedFrom, item order, numeric review order, required ids, labels, acceptance checklist item references, sanitized action text, sanitized stop condition text, `pnpm verify:*` gate labels, blocked scopes, and redaction flags;
3. reject forbidden raw markers such as private paths, raw provider payloads, prompts, logs, scanner contents, adapter stdout/stderr, secrets, CI artifact upload, file export, archive creation, external-link behavior, local file-open behavior, and review-state persistence;
4. run the Phase 31 focused frontend tests;
5. run the generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --check`;
6. run upstream `pnpm verify:phase30-release-evidence-acceptance-checklist-gate`;
7. run `git diff --check`;
8. confirm Phase 18 through Phase 30 gates do not depend on Phase 31.

## 7. Red Test Requirements

Before implementation:

- `releaseReadiness.test.ts` must expect `reviewSequenceSchemaVersion`, `reviewSequenceCountLabel`, and ordered review sequence item ids.
- `SettingsPanel.test.tsx` must expect `发布证据评审顺序`, representative review labels, and no `导出评审顺序`, `运行评审顺序门禁`, or `记录评审进度` action.
- `scripts/tests/test_phase31_release_evidence_review_sequence.py` must call the future Phase 31 verifier.

Expected Red result: frontend tests fail because generated review sequence fields and UI are missing, and pytest fails because `scripts/verify_phase31_release_evidence_review_sequence.py` does not exist.

## 8. Self-Review

- Scope is static metadata, docs, and verification only.
- No Tauri command, source provider, Command Broker, scanner, retention, CI artifact, export, archive, external-link, file-open, review-state persistence, or runtime behavior changes are required.
- The sequence stores sanitized labels, acceptance checklist item ids, numeric order, action text, stop condition text, and `pnpm verify:*` command labels only.
- Phase 31 depends on Phase 30, but Phase 18 through Phase 30 must not depend on Phase 31.
