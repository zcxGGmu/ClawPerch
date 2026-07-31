# ClawPerch V5 Phase 28 Release Evidence Catalog Design

## 1. Goal

Add a static release evidence catalog so Settings can show the safe evidence surfaces that prove ClawPerch V5 remains within the approved release boundaries.

Phase 28 answers a narrow review question: "When an operator needs release evidence, which checked-in artifact label and existing safe `pnpm verify:*` command should they inspect without adding runtime access, exports, archives, uploads, or external links?"

## 2. Non-Goals

Phase 28 does not:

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
- collect evidence review state.

## 3. Current State

- `docs/release/clawperch-v5-safety-gate-index.json` records the current safety chain and blocked scopes.
- `docs/release/clawperch-v5-release-readiness-history.json` records sanitized Phase 18 through Phase 8 history.
- `docs/release/clawperch-v5-release-readiness-review.json` records the Phase 20 review checklist.
- `docs/release/clawperch-v5-release-readiness-boundary-matrix.json` records the Phase 21 boundary matrix.
- `docs/release/clawperch-v5-release-handoff-packet.json` records the Phase 22 handoff packet.
- `docs/release/clawperch-v5-release-risk-register.json` records the Phase 23 risk register.
- `docs/release/clawperch-v5-release-decision-summary.json` records the Phase 24 release decision summary.
- `docs/release/clawperch-v5-release-operator-runbook.json` records the Phase 25 operator sequence.
- `docs/release/clawperch-v5-release-troubleshooting-index.json` records the Phase 26 safe failure map.
- `docs/release/clawperch-v5-release-readiness-glossary.json` records the Phase 27 boundary terms.
- `scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary` generates the current full Settings release-readiness metadata.
- Phase 18 through Phase 27 checks must stay independent from Phase 28 optional metadata.

## 4. Evidence Catalog Contract

Create `docs/release/clawperch-v5-release-evidence-catalog.json`:

```json
{
  "schemaVersion": "clawperch.release-evidence-catalog.v1",
  "generatedFrom": [
    "docs/release/clawperch-v5-safety-gate-index.json",
    "docs/release/clawperch-v5-release-readiness-history.json",
    "docs/release/clawperch-v5-release-readiness-review.json",
    "docs/release/clawperch-v5-release-readiness-boundary-matrix.json",
    "docs/release/clawperch-v5-release-handoff-packet.json",
    "docs/release/clawperch-v5-release-risk-register.json",
    "docs/release/clawperch-v5-release-decision-summary.json",
    "docs/release/clawperch-v5-release-operator-runbook.json",
    "docs/release/clawperch-v5-release-troubleshooting-index.json",
    "docs/release/clawperch-v5-release-readiness-glossary.json"
  ],
  "updatedAt": "2026-07-29",
  "items": [
    {
      "id": "gate-chain-evidence",
      "label": "Gate chain evidence",
      "artifactPath": "docs/release/clawperch-v5-safety-gate-index.json",
      "reviewPurpose": "Confirm release gate order and blocked high-risk scopes.",
      "evidenceCommand": "pnpm verify:phase16-safety-index-gate"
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

The final implementation uses six ordered evidence entries:

1. `gate-chain-evidence` points to the safety gate index.
2. `static-metadata-evidence` points to generated Settings release-readiness metadata.
3. `handoff-evidence` points to the next-startup handoff prompt.
4. `release-candidate-evidence` points to the manual QA checklist.
5. `sensitive-boundary-evidence` points to the sensitive-marker verifier.
6. `troubleshooting-evidence` points to the troubleshooting index.

Each item stores only an id, label, repository-relative artifact path, sanitized review purpose, and a `pnpm verify:*` evidence command label.

## 5. Settings Metadata Contract

Extend generated `releaseReadiness.ts` with:

- `evidenceCatalogSchemaVersion`;
- `evidenceCatalogUpdatedAt`;
- `evidenceCatalogCountLabel`;
- `evidenceCatalogItems`.

Each `evidenceCatalogItems` entry contains:

- `id`;
- `label`;
- `artifactPath`;
- `reviewPurpose`;
- `evidenceCommand`.

Settings renders a read-only section labeled `发布证据目录` inside the existing `发布就绪` panel. It must not add buttons, IPC calls, runtime file reads, shell execution, file export, archive creation, upload behavior, retention changes, external links, local file open behavior, or gate-running actions.

## 6. Verification Gate

Add `scripts/verify_phase28_release_evidence_catalog.py` and root script `pnpm verify:phase28-release-evidence-catalog-gate`.

The verifier must:

1. require ADR 0025, this spec, the implementation plan, evidence catalog JSON, generator, generated metadata, tests, README, task docs, Phase 27 verifier, Phase 26 verifier, Phase 25 verifier, Phase 24 verifier, Phase 23 verifier, Phase 22 verifier, Phase 21 verifier, Phase 20 verifier, Phase 19 verifier, and Phase 18 verifier;
2. validate catalog schema version, item order, required ids, labels, repository-relative artifact paths, review purposes, `pnpm verify:*` evidence command labels, blocked scopes, and redaction flags;
3. reject forbidden raw markers such as private paths, raw provider payloads, prompts, logs, scanner contents, adapter stdout/stderr, secrets, CI artifact upload, file export, archive creation, external-link behavior, and local file-open behavior;
4. run the Phase 28 focused frontend tests;
5. run the generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --check`;
6. run upstream `pnpm verify:phase27-release-readiness-glossary-gate`;
7. run `git diff --check`;
8. confirm Phase 18 through Phase 27 gates do not depend on Phase 28.

## 7. Red Test Requirements

Before implementation:

- `releaseReadiness.test.ts` must expect `evidenceCatalogSchemaVersion`, `evidenceCatalogCountLabel`, and ordered evidence catalog item ids.
- `SettingsPanel.test.tsx` must expect `发布证据目录`, representative evidence labels, and no `导出证据目录` or `运行证据目录门禁` action.
- `scripts/tests/test_phase28_release_evidence_catalog.py` must call the future Phase 28 verifier.

Expected Red result: frontend tests fail because generated evidence catalog fields and UI are missing, and pytest fails because `scripts/verify_phase28_release_evidence_catalog.py` does not exist.

## 8. Self-Review

- Scope is static metadata, docs, and verification only.
- No Tauri command, source provider, Command Broker, scanner, retention, CI artifact, export, archive, external-link, file-open, or runtime behavior changes are required.
- The catalog stores sanitized labels, repository-relative artifact labels, review-purpose text, and `pnpm verify:*` command labels only.
- Phase 28 depends on Phase 27, but Phase 18 through Phase 27 must not depend on Phase 28.
