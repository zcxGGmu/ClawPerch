# ClawPerch V5 Phase 29 Release Evidence Coverage Matrix Design

## 1. Goal

Add a static release evidence coverage matrix so Settings can show which safe checked-in evidence surfaces cover each blocked ClawPerch V5 release boundary.

Phase 29 answers a narrow review question: "For each blocked runtime/source/command/scanner/privacy/artifact boundary, which existing evidence catalog entries and gate labels should a reviewer inspect without adding runtime access, exports, archives, uploads, external links, or local file-open behavior?"

## 2. Non-Goals

Phase 29 does not:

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

- `docs/release/clawperch-v5-release-evidence-catalog.json` records six safe evidence catalog entries.
- `docs/release/clawperch-v5-release-readiness-boundary-matrix.json` records allowed and blocked release boundaries.
- `docs/release/clawperch-v5-release-readiness-glossary.json` records boundary vocabulary.
- `scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog` generates the current full Settings release-readiness metadata.
- Phase 18 through Phase 28 checks must stay independent from Phase 29 optional metadata.

## 4. Coverage Matrix Contract

Create `docs/release/clawperch-v5-release-evidence-coverage-matrix.json`:

```json
{
  "schemaVersion": "clawperch.release-evidence-coverage-matrix.v1",
  "generatedFrom": [
    "docs/release/clawperch-v5-safety-gate-index.json",
    "docs/release/clawperch-v5-release-readiness-boundary-matrix.json",
    "docs/release/clawperch-v5-release-readiness-glossary.json",
    "docs/release/clawperch-v5-release-evidence-catalog.json"
  ],
  "updatedAt": "2026-07-29",
  "items": [
    {
      "id": "runtime-boundary-coverage",
      "label": "Runtime boundary coverage",
      "coveredBoundary": "fixture default and disabled real providers",
      "evidenceItemIds": ["gate-chain-evidence", "static-metadata-evidence"],
      "gateCommands": ["pnpm verify:phase8-release-gate", "pnpm verify:phase16-safety-index-gate"],
      "reviewerCheck": "Confirm fixture mode remains deterministic and real providers stay disabled by default."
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

The final implementation uses six ordered coverage entries:

1. `runtime-boundary-coverage` maps fixture/default runtime evidence.
2. `scanner-boundary-coverage` maps Local Scanner allowlist evidence.
3. `command-boundary-coverage` maps Command Broker dangerous-block evidence.
4. `privacy-redaction-coverage` maps raw payload and raw command output redaction evidence.
5. `artifact-boundary-coverage` maps export/archive/upload blocked evidence.
6. `handoff-coverage` maps restart and operator handoff evidence.

Each item stores only an id, label, sanitized covered-boundary text, existing evidence catalog item ids, existing `pnpm verify:*` gate labels, and reviewer check text.

## 5. Settings Metadata Contract

Extend generated `releaseReadiness.ts` with:

- `coverageMatrixSchemaVersion`;
- `coverageMatrixUpdatedAt`;
- `coverageMatrixCountLabel`;
- `coverageMatrixItems`.

Each `coverageMatrixItems` entry contains:

- `id`;
- `label`;
- `coveredBoundary`;
- `evidenceItemIds`;
- `gateCommands`;
- `reviewerCheck`.

Settings renders a read-only section labeled `发布证据覆盖矩阵` inside the existing `发布就绪` panel. It must not add buttons, IPC calls, runtime file reads, shell execution, file export, archive creation, upload behavior, retention changes, external links, local file open behavior, or gate-running actions.

## 6. Verification Gate

Add `scripts/verify_phase29_release_evidence_coverage_matrix.py` and root script `pnpm verify:phase29-release-evidence-coverage-matrix-gate`.

The verifier must:

1. require ADR 0026, this spec, the implementation plan, coverage matrix JSON, generator, generated metadata, tests, README, task docs, Phase 28 verifier, Phase 27 verifier, and upstream release metadata files;
2. validate coverage schema version, generatedFrom, item order, required ids, labels, covered-boundary text, evidence catalog item references, `pnpm verify:*` gate labels, blocked scopes, and redaction flags;
3. reject forbidden raw markers such as private paths, raw provider payloads, prompts, logs, scanner contents, adapter stdout/stderr, secrets, CI artifact upload, file export, archive creation, external-link behavior, and local file-open behavior;
4. run the Phase 29 focused frontend tests;
5. run the generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --check`;
6. run upstream `pnpm verify:phase28-release-evidence-catalog-gate`;
7. run `git diff --check`;
8. confirm Phase 18 through Phase 28 gates do not depend on Phase 29.

## 7. Red Test Requirements

Before implementation:

- `releaseReadiness.test.ts` must expect `coverageMatrixSchemaVersion`, `coverageMatrixCountLabel`, and ordered coverage matrix item ids.
- `SettingsPanel.test.tsx` must expect `发布证据覆盖矩阵`, representative coverage labels, and no `导出覆盖矩阵` or `运行覆盖矩阵门禁` action.
- `scripts/tests/test_phase29_release_evidence_coverage_matrix.py` must call the future Phase 29 verifier.

Expected Red result: frontend tests fail because generated coverage matrix fields and UI are missing, and pytest fails because `scripts/verify_phase29_release_evidence_coverage_matrix.py` does not exist.

## 8. Self-Review

- Scope is static metadata, docs, and verification only.
- No Tauri command, source provider, Command Broker, scanner, retention, CI artifact, export, archive, external-link, file-open, or runtime behavior changes are required.
- The matrix stores sanitized labels, boundary summaries, evidence catalog item ids, reviewer-check text, and `pnpm verify:*` command labels only.
- Phase 29 depends on Phase 28, but Phase 18 through Phase 28 must not depend on Phase 29.
