# ClawPerch V5 Phase 26 Release Troubleshooting Index Design

## 1. Goal

Add a static release troubleshooting index so Settings can show the safe first-response map for common release gate failures after an operator reads the Phase 25 runbook.

Phase 26 answers a narrow review question: "If a release-readiness gate fails, which existing safe evidence command and sanitized doc path should an operator check first without collecting raw output or launching UI actions?"

## 2. Non-Goals

Phase 26 does not:

- add runtime source ingestion or provider reads;
- enable logs ingestion;
- enable `local-guarded` mutations;
- enable dangerous commands;
- expand Local Scanner access;
- add retention behavior beyond Phase 11;
- persist raw provider payloads or raw command output;
- upload CI artifacts;
- export files or create archives;
- run gates from the Settings UI;
- collect troubleshooting session state.

## 3. Current State

- `docs/release/clawperch-v5-safety-gate-index.json` records the current safety chain and blocked scopes.
- `docs/release/clawperch-v5-release-readiness-history.json` records sanitized Phase 18 through Phase 8 history.
- `docs/release/clawperch-v5-release-readiness-review.json` records the Phase 20 review checklist.
- `docs/release/clawperch-v5-release-readiness-boundary-matrix.json` records the Phase 21 boundary matrix.
- `docs/release/clawperch-v5-release-handoff-packet.json` records the Phase 22 handoff packet.
- `docs/release/clawperch-v5-release-risk-register.json` records the Phase 23 risk register.
- `docs/release/clawperch-v5-release-decision-summary.json` records the Phase 24 release decision summary.
- `docs/release/clawperch-v5-release-operator-runbook.json` records the Phase 25 operator sequence.
- `docs/release/clawperch-v5-mvp-release-notes.md` and `docs/release/clawperch-v5-mvp-qa.md` record known release scope and manual QA.
- `scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook` generates the current full Settings release-readiness metadata.
- Phase 18 through Phase 25 checks must stay independent from Phase 26 optional metadata.

## 4. Troubleshooting Index Contract

Create `docs/release/clawperch-v5-release-troubleshooting-index.json`:

```json
{
  "schemaVersion": "clawperch.release-troubleshooting-index.v1",
  "generatedFrom": [
    "docs/release/clawperch-v5-safety-gate-index.json",
    "docs/release/clawperch-v5-release-readiness-history.json",
    "docs/release/clawperch-v5-release-readiness-review.json",
    "docs/release/clawperch-v5-release-readiness-boundary-matrix.json",
    "docs/release/clawperch-v5-release-handoff-packet.json",
    "docs/release/clawperch-v5-release-risk-register.json",
    "docs/release/clawperch-v5-release-decision-summary.json",
    "docs/release/clawperch-v5-release-operator-runbook.json",
    "docs/release/clawperch-v5-mvp-release-notes.md",
    "docs/release/clawperch-v5-mvp-qa.md"
  ],
  "updatedAt": "2026-07-28",
  "items": [
    {
      "id": "gate-chain-failure",
      "label": "Gate chain failure",
      "symptom": "A release-readiness gate reports a failed upstream gate label.",
      "safeCheck": "Start from the highest Phase 25 gate and identify the existing pnpm verify label that failed.",
      "recoveryHint": "Rerun only existing documented gates from the terminal and keep raw output out of checked-in metadata.",
      "evidenceCommand": "pnpm verify:phase25-release-operator-runbook-gate"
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

The final implementation uses six ordered troubleshooting items:

1. `gate-chain-failure` maps upstream gate failures to the Phase 25 gate.
2. `metadata-drift-failure` maps generated Settings metadata drift to the Phase 25 gate.
3. `sensitive-boundary-failure` maps raw marker failures to the sensitive-marker gate.
4. `handoff-freshness-failure` maps stale startup status to the Phase 15 handoff gate.
5. `release-candidate-smoke-failure` maps release smoke failures to the V5 release gate.
6. `operator-sequence-gap` maps missing runbook sequence evidence to the Phase 25 gate.

Each item stores only sanitized symptom text, safe check text, recovery hint text, and `pnpm verify:*` evidence command labels.

## 5. Settings Metadata Contract

Extend generated `releaseReadiness.ts` with:

- `troubleshootingSchemaVersion`;
- `troubleshootingUpdatedAt`;
- `troubleshootingCountLabel`;
- `troubleshootingItems`.

Each `troubleshootingItems` entry contains:

- `id`;
- `label`;
- `symptom`;
- `safeCheck`;
- `recoveryHint`;
- `evidenceCommand`.

Settings renders a read-only section labeled `发布排障索引` inside the existing `发布就绪` panel. It must not add buttons, IPC calls, runtime file reads, shell execution, file export, archive creation, upload behavior, retention changes, or gate-running actions.

## 6. Verification Gate

Add `scripts/verify_phase26_release_troubleshooting_index.py` and root script `pnpm verify:phase26-release-troubleshooting-index-gate`.

The verifier must:

1. require ADR 0023, this spec, the implementation plan, troubleshooting JSON, generator, generated metadata, tests, README, task docs, Phase 25 verifier, Phase 24 verifier, Phase 23 verifier, Phase 22 verifier, Phase 21 verifier, Phase 20 verifier, Phase 19 verifier, and Phase 18 verifier;
2. validate troubleshooting schema version, item order, required item ids, symptom text, safe check text, recovery hint text, `pnpm verify:*` evidence command labels, blocked scopes, and redaction flags;
3. reject forbidden raw markers such as private paths, raw provider payloads, prompts, logs, scanner contents, adapter stdout/stderr, secrets, CI artifact upload, file export, and archive creation;
4. run the Phase 26 focused frontend tests;
5. run the generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --check`;
6. run upstream `pnpm verify:phase25-release-operator-runbook-gate`;
7. run `git diff --check`;
8. confirm Phase 18 through Phase 25 gates do not depend on Phase 26.

## 7. Red Test Requirements

Before implementation:

- `releaseReadiness.test.ts` must expect `troubleshootingSchemaVersion`, `troubleshootingCountLabel`, and ordered troubleshooting item ids.
- `SettingsPanel.test.tsx` must expect `发布排障索引`, representative troubleshooting labels, and no `导出排障索引` or `运行排障门禁` action.
- `scripts/tests/test_phase26_release_troubleshooting_index.py` must call the future Phase 26 verifier.

Expected Red result: frontend tests fail because generated troubleshooting fields and UI are missing, and pytest fails because `scripts/verify_phase26_release_troubleshooting_index.py` does not exist.

## 8. Self-Review

- Scope is static metadata, docs, and verification only.
- No Tauri command, source provider, Command Broker, scanner, retention, CI artifact, export, archive, or runtime behavior changes are required.
- The troubleshooting index stores sanitized labels, symptom text, safe check text, recovery hint text, and `pnpm verify:*` command labels only.
- Phase 26 depends on Phase 25, but Phase 18 through Phase 25 must not depend on Phase 26.
