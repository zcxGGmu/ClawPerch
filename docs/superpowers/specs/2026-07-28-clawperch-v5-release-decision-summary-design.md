# ClawPerch V5 Phase 24 Release Decision Summary Design

## 1. Goal

Add a static release decision summary so Settings can show the current post-MVP release decision, the rationale for that decision, and the safe gate label that proves each decision condition is still bounded.

Phase 24 answers a narrow review question: "What is the current release decision, and which existing safe evidence proves the decision remains within the Phase 8-23 boundaries?"

## 2. Non-Goals

Phase 24 does not:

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
- `docs/release/clawperch-v5-mvp-release-notes.md` and `docs/release/clawperch-v5-mvp-qa.md` record known release scope and manual QA.
- `scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk` generates the current full Settings release-readiness metadata.
- Phase 18, Phase 19, Phase 20, Phase 21, Phase 22, and Phase 23 checks must stay independent from Phase 24 optional metadata.

## 4. Decision Summary Contract

Create `docs/release/clawperch-v5-release-decision-summary.json`:

```json
{
  "schemaVersion": "clawperch.release-decision-summary.v1",
  "generatedFrom": [
    "docs/release/clawperch-v5-safety-gate-index.json",
    "docs/release/clawperch-v5-release-readiness-history.json",
    "docs/release/clawperch-v5-release-readiness-review.json",
    "docs/release/clawperch-v5-release-readiness-boundary-matrix.json",
    "docs/release/clawperch-v5-release-handoff-packet.json",
    "docs/release/clawperch-v5-release-risk-register.json",
    "docs/release/clawperch-v5-mvp-release-notes.md",
    "docs/release/clawperch-v5-mvp-qa.md"
  ],
  "updatedAt": "2026-07-28",
  "decision": "release-candidate-ready-for-review",
  "items": [
    {
      "id": "gate-chain-green",
      "label": "Safety gate chain remains green",
      "status": "ready",
      "rationale": "The current Phase 23 chain covers Phase 22 through Phase 14 upstream gates and explicit Phase 13 through Phase 8 gates.",
      "evidenceCommand": "pnpm verify:phase23-release-risk-register-gate"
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

The final implementation uses five ordered decision items:

1. `gate-chain-green` maps current gate evidence to the Phase 23 gate.
2. `risk-register-reviewed` maps known-risk review to the Phase 23 gate.
3. `handoff-artifacts-ready` maps artifact review to the Phase 22 gate.
4. `blocked-scopes-unchanged` maps operating boundary posture to the Phase 21 gate.
5. `manual-qa-bounded` maps MVP QA readiness to the V5 release gate.

Each item stores only sanitized labels, status text, rationale text, and `pnpm verify:*` evidence command labels.

## 5. Settings Metadata Contract

Extend generated `releaseReadiness.ts` with:

- `decisionSchemaVersion`;
- `decisionUpdatedAt`;
- `decisionLabel`;
- `decisionCountLabel`;
- `decisionItems`.

Each `decisionItems` entry contains:

- `id`;
- `label`;
- `status`;
- `rationale`;
- `evidenceCommand`.

Settings renders a read-only section labeled `发布决策摘要` inside the existing `发布就绪` panel. It must not add buttons, IPC calls, runtime file reads, shell execution, file export, archive creation, upload behavior, or gate-running actions.

## 6. Verification Gate

Add `scripts/verify_phase24_release_decision_summary.py` and root script `pnpm verify:phase24-release-decision-summary-gate`.

The verifier must:

1. require ADR 0021, this spec, the implementation plan, decision summary JSON, generator, generated metadata, tests, README, task docs, Phase 23 verifier, Phase 22 verifier, Phase 21 verifier, Phase 20 verifier, Phase 19 verifier, and Phase 18 verifier;
2. validate decision schema version, decision value, item order, required item ids, status labels, `pnpm verify:*` evidence command labels, blocked scopes, and redaction flags;
3. reject forbidden raw markers such as private paths, raw provider payloads, prompts, logs, scanner contents, adapter stdout/stderr, secrets, CI artifact upload, file export, and archive creation;
4. run the Phase 24 focused frontend tests;
5. run the generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --check`;
6. run upstream `pnpm verify:phase23-release-risk-register-gate`;
7. run `git diff --check`;
8. confirm Phase 18, Phase 19, Phase 20, Phase 21, Phase 22, and Phase 23 gates do not depend on Phase 24.

## 7. Red Test Requirements

Before implementation:

- `releaseReadiness.test.ts` must expect `decisionSchemaVersion`, `decisionLabel`, `decisionCountLabel`, and ordered decision item ids.
- `SettingsPanel.test.tsx` must expect `发布决策摘要`, representative decision labels, and no `导出决策摘要` or `运行决策门禁` action.
- `scripts/tests/test_phase24_release_decision_summary.py` must call the future Phase 24 verifier.

Expected Red result: frontend tests fail because generated decision fields and UI are missing, and pytest fails because `scripts/verify_phase24_release_decision_summary.py` does not exist.

## 8. Self-Review

- Scope is static metadata, docs, and verification only.
- No Tauri command, source provider, Command Broker, scanner, retention, CI artifact, export, archive, or runtime behavior changes are required.
- The summary stores sanitized labels, status text, rationale text, and `pnpm verify:*` command labels only.
- Phase 24 depends on Phase 23, but Phase 18, Phase 19, Phase 20, Phase 21, Phase 22, and Phase 23 must not depend on Phase 24.
