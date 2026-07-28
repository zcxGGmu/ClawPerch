# ClawPerch V5 Phase 23 Release Risk Register Design

## 1. Goal

Add a static release risk register so Settings can show the remaining post-MVP release risks, their mitigations, and the safe gate label that proves each risk boundary is still covered.

Phase 23 answers a narrow review question: "Which known release risks remain, and which existing safe gate proves each risk is still bounded?"

## 2. Non-Goals

Phase 23 does not:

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
- `docs/release/clawperch-v5-mvp-release-notes.md` and `docs/release/clawperch-v5-mvp-qa.md` record known release scope and manual QA.
- `scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff` generates the current full Settings release-readiness metadata.
- Phase 18, Phase 19, Phase 20, Phase 21, and Phase 22 checks must stay independent from Phase 23 optional metadata.

## 4. Risk Register Contract

Create `docs/release/clawperch-v5-release-risk-register.json`:

```json
{
  "schemaVersion": "clawperch.release-risk-register.v1",
  "generatedFrom": [
    "docs/release/clawperch-v5-safety-gate-index.json",
    "docs/release/clawperch-v5-release-readiness-history.json",
    "docs/release/clawperch-v5-release-readiness-review.json",
    "docs/release/clawperch-v5-release-readiness-boundary-matrix.json",
    "docs/release/clawperch-v5-release-handoff-packet.json",
    "docs/release/clawperch-v5-mvp-release-notes.md",
    "docs/release/clawperch-v5-mvp-qa.md"
  ],
  "updatedAt": "2026-07-28",
  "items": [
    {
      "id": "fixture-mode-release-default",
      "label": "Fixture mode remains release default",
      "category": "runtime-boundary",
      "severity": "medium",
      "riskStatement": "Operators may mistake fixture-safe release behavior for enabled real-source operation.",
      "mitigation": "Keep real providers disabled by default and verify fixture determinism before handoff.",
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

The final implementation uses six ordered risk items:

1. `fixture-mode-release-default` maps release-default ambiguity to the Phase 8 gate.
2. `local-scanner-scope` maps scanner scope drift to the Phase 8 gate.
3. `command-boundary` maps dangerous command drift to the Phase 16 gate.
4. `raw-payload-boundary` maps raw payload leakage to the sensitive marker gate.
5. `release-metadata-drift` maps static metadata drift to the Phase 22 gate.
6. `export-artifact-boundary` maps accidental export/archive behavior to the Phase 22 gate.

Each item stores only sanitized labels, category labels, severity labels, risk/mitigation text, and `pnpm verify:*` evidence command labels.

## 5. Settings Metadata Contract

Extend generated `releaseReadiness.ts` with:

- `riskSchemaVersion`;
- `riskUpdatedAt`;
- `riskCountLabel`;
- `riskItems`.

Each `riskItems` entry contains:

- `id`;
- `label`;
- `category`;
- `severity`;
- `riskStatement`;
- `mitigation`;
- `evidenceCommand`.

Settings renders a read-only section labeled `发布风险登记` inside the existing `发布就绪` panel. It must not add buttons, IPC calls, runtime file reads, shell execution, file export, archive creation, upload behavior, or gate-running actions.

## 6. Verification Gate

Add `scripts/verify_phase23_release_risk_register.py` and root script `pnpm verify:phase23-release-risk-register-gate`.

The verifier must:

1. require ADR 0020, this spec, the implementation plan, risk register JSON, generator, generated metadata, tests, README, task docs, Phase 22 verifier, Phase 21 verifier, Phase 20 verifier, Phase 19 verifier, and Phase 18 verifier;
2. validate register schema version, item order, required item ids, severity labels, `pnpm verify:*` evidence command labels, blocked scopes, and redaction flags;
3. reject forbidden raw markers such as private paths, raw provider payloads, prompts, logs, scanner contents, adapter stdout/stderr, secrets, CI artifact upload, file export, and archive creation;
4. run the Phase 23 focused frontend tests;
5. run the generator `--include-history --include-review --include-boundary --include-handoff --include-risk --check`;
6. run upstream `pnpm verify:phase22-release-handoff-packet-gate`;
7. run `git diff --check`;
8. confirm Phase 18, Phase 19, Phase 20, Phase 21, and Phase 22 gates do not depend on Phase 23.

## 7. Red Test Requirements

Before implementation:

- `releaseReadiness.test.ts` must expect `riskSchemaVersion`, `riskCountLabel`, and ordered risk item ids.
- `SettingsPanel.test.tsx` must expect `发布风险登记`, representative risk labels, and no `导出风险登记` or `运行风险门禁` action.
- `scripts/tests/test_phase23_release_risk_register.py` must call the future Phase 23 verifier.

Expected Red result: frontend tests fail because generated risk fields and UI are missing, and pytest fails because `scripts/verify_phase23_release_risk_register.py` does not exist.

## 8. Self-Review

- Scope is static metadata, docs, and verification only.
- No Tauri command, source provider, Command Broker, scanner, retention, CI artifact, export, archive, or runtime behavior changes are required.
- The register stores sanitized labels, risk/mitigation text, and `pnpm verify:*` command labels only.
- Phase 23 depends on Phase 22, but Phase 18, Phase 19, Phase 20, Phase 21, and Phase 22 must not depend on Phase 23.
