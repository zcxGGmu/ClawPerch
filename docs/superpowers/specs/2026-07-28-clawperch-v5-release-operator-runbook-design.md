# ClawPerch V5 Phase 25 Release Operator Runbook Design

## 1. Goal

Add a static release operator runbook so Settings can show the ordered review sequence an operator should follow after reading the Phase 24 decision summary.

Phase 25 answers a narrow review question: "What is the safe, static order for reviewing the release candidate evidence without launching runtime actions or creating export artifacts?"

## 2. Non-Goals

Phase 25 does not:

- add runtime source ingestion or provider reads;
- enable logs ingestion;
- enable `local-guarded` mutations;
- enable dangerous commands;
- expand Local Scanner access;
- add retention behavior beyond Phase 11;
- persist raw provider payloads or raw command output;
- upload CI artifacts;
- export files or create archives;
- run gates from the Settings UI.

## 3. Current State

- `docs/release/clawperch-v5-safety-gate-index.json` records the current safety chain and blocked scopes.
- `docs/release/clawperch-v5-release-readiness-history.json` records sanitized Phase 18 through Phase 8 history.
- `docs/release/clawperch-v5-release-readiness-review.json` records the Phase 20 review checklist.
- `docs/release/clawperch-v5-release-readiness-boundary-matrix.json` records the Phase 21 boundary matrix.
- `docs/release/clawperch-v5-release-handoff-packet.json` records the Phase 22 handoff packet.
- `docs/release/clawperch-v5-release-risk-register.json` records the Phase 23 risk register.
- `docs/release/clawperch-v5-release-decision-summary.json` records the Phase 24 release decision summary.
- `docs/release/clawperch-v5-mvp-release-notes.md` and `docs/release/clawperch-v5-mvp-qa.md` record known release scope and manual QA.
- `scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision` generates the current full Settings release-readiness metadata.
- Phase 18 through Phase 24 checks must stay independent from Phase 25 optional metadata.

## 4. Operator Runbook Contract

Create `docs/release/clawperch-v5-release-operator-runbook.json`:

```json
{
  "schemaVersion": "clawperch.release-operator-runbook.v1",
  "generatedFrom": [
    "docs/release/clawperch-v5-safety-gate-index.json",
    "docs/release/clawperch-v5-release-readiness-history.json",
    "docs/release/clawperch-v5-release-readiness-review.json",
    "docs/release/clawperch-v5-release-readiness-boundary-matrix.json",
    "docs/release/clawperch-v5-release-handoff-packet.json",
    "docs/release/clawperch-v5-release-risk-register.json",
    "docs/release/clawperch-v5-release-decision-summary.json",
    "docs/release/clawperch-v5-mvp-release-notes.md",
    "docs/release/clawperch-v5-mvp-qa.md"
  ],
  "updatedAt": "2026-07-28",
  "items": [
    {
      "id": "confirm-startup-state",
      "label": "Confirm startup state",
      "operatorAction": "Confirm branch, status, and latest handoff before reviewing the release candidate.",
      "expectedResult": "Reviewer starts from the newest Phase 24 handoff and a clean working tree.",
      "evidenceCommand": "pnpm verify:phase15-safety-handoff-gate"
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

The final implementation uses six ordered runbook items:

1. `confirm-startup-state` maps restart posture to the Phase 15 handoff gate.
2. `review-decision-summary` maps decision review to the Phase 24 gate.
3. `review-risk-register` maps known-risk review to the Phase 23 gate.
4. `review-handoff-packet` maps artifact review to the Phase 22 gate.
5. `run-release-candidate-gate` maps release candidate verification to the V5 release gate.
6. `confirm-sensitive-boundary` maps privacy review to the sensitive-marker gate.

Each item stores only sanitized labels, operator action text, expected result text, and `pnpm verify:*` evidence command labels.

## 5. Settings Metadata Contract

Extend generated `releaseReadiness.ts` with:

- `runbookSchemaVersion`;
- `runbookUpdatedAt`;
- `runbookCountLabel`;
- `runbookItems`.

Each `runbookItems` entry contains:

- `id`;
- `label`;
- `operatorAction`;
- `expectedResult`;
- `evidenceCommand`.

Settings renders a read-only section labeled `发布操作手册` inside the existing `发布就绪` panel. It must not add buttons, IPC calls, runtime file reads, shell execution, file export, archive creation, upload behavior, or gate-running actions.

## 6. Verification Gate

Add `scripts/verify_phase25_release_operator_runbook.py` and root script `pnpm verify:phase25-release-operator-runbook-gate`.

The verifier must:

1. require ADR 0022, this spec, the implementation plan, operator runbook JSON, generator, generated metadata, tests, README, task docs, Phase 24 verifier, Phase 23 verifier, Phase 22 verifier, Phase 21 verifier, Phase 20 verifier, Phase 19 verifier, and Phase 18 verifier;
2. validate runbook schema version, item order, required item ids, operator action text, expected result text, `pnpm verify:*` evidence command labels, blocked scopes, and redaction flags;
3. reject forbidden raw markers such as private paths, raw provider payloads, prompts, logs, scanner contents, adapter stdout/stderr, secrets, CI artifact upload, file export, and archive creation;
4. run the Phase 25 focused frontend tests;
5. run the generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --check`;
6. run upstream `pnpm verify:phase24-release-decision-summary-gate`;
7. run `git diff --check`;
8. confirm Phase 18 through Phase 24 gates do not depend on Phase 25.

## 7. Red Test Requirements

Before implementation:

- `releaseReadiness.test.ts` must expect `runbookSchemaVersion`, `runbookCountLabel`, and ordered runbook item ids.
- `SettingsPanel.test.tsx` must expect `发布操作手册`, representative runbook labels, and no `导出操作手册` or `运行操作手册门禁` action.
- `scripts/tests/test_phase25_release_operator_runbook.py` must call the future Phase 25 verifier.

Expected Red result: frontend tests fail because generated runbook fields and UI are missing, and pytest fails because `scripts/verify_phase25_release_operator_runbook.py` does not exist.

## 8. Self-Review

- Scope is static metadata, docs, and verification only.
- No Tauri command, source provider, Command Broker, scanner, retention, CI artifact, export, archive, or runtime behavior changes are required.
- The runbook stores sanitized labels, operator action text, expected result text, and `pnpm verify:*` command labels only.
- Phase 25 depends on Phase 24, but Phase 18 through Phase 24 must not depend on Phase 25.
