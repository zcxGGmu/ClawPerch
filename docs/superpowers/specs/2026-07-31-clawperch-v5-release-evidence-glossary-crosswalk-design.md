# ClawPerch V5 Phase 37 Release Evidence Glossary Crosswalk Design

> Status: Phase 37 post-MVP release-hardening spec
> Scope: checked-in static release evidence glossary crosswalk metadata and inert Settings rendering only
> Startup evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `223270c docs: 记录 Phase 36 发布证据门禁评审 FAQ 状态`.

## Goal

Add a static release evidence glossary crosswalk so Settings can show how approved release-readiness glossary terms map to checked-in evidence catalog surfaces, without extending Phase 36 FAQ behavior and without adding runtime access, command execution, exports, archives, uploads, external links, local file-open behavior, FAQ-state persistence, review-state persistence, drill-progress persistence, dependency-state persistence, or failure-state persistence.

Phase 37 answers a narrow review question: "When a reviewer sees a release-readiness term, which checked-in evidence surface proves the term remains bounded, and what unsafe interpretation must remain blocked?"

## Non-Goals

Phase 37 does not:

- run any `pnpm verify:*` command from the UI;
- add a Tauri command, IPC call, source provider, scanner behavior, Command Broker behavior, or retention behavior;
- continue the Phase 36 reviewer FAQ chain or add FAQ-answer state;
- read local files from the UI;
- export files or create archives;
- upload CI artifacts;
- open external links or local paths;
- persist crosswalk state, FAQ state, review state, failure state, dependency state, drill progress, prompts, logs, raw provider payloads, raw command output, scanner file contents, or adapter stdout/stderr.

## Inputs

- `docs/release/clawperch-v5-safety-gate-index.json` remains the blocked-scope and redaction source.
- `docs/release/clawperch-v5-release-readiness-glossary.json` records seven approved release-readiness terms.
- `docs/release/clawperch-v5-release-evidence-catalog.json` records six checked-in evidence surfaces.
- `scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog` generates the current evidence catalog Settings metadata.
- Phase 18 through Phase 28 checks must stay independent from Phase 37 optional metadata.
- Phase 29 through Phase 36 checks must not depend on Phase 37 optional metadata.

## Metadata Contract

Create `docs/release/clawperch-v5-release-evidence-glossary-crosswalk.json`:

```json
{
  "schemaVersion": "clawperch.release-evidence-glossary-crosswalk.v1",
  "generatedFrom": [
    "docs/release/clawperch-v5-safety-gate-index.json",
    "docs/release/clawperch-v5-release-readiness-glossary.json",
    "docs/release/clawperch-v5-release-evidence-catalog.json"
  ],
  "updatedAt": "2026-07-31",
  "items": [
    {
      "id": "runtime-term-crosswalk",
      "label": "Runtime evidence term crosswalk",
      "glossaryTermId": "fixture-mode",
      "evidenceCatalogItemId": "gate-chain-evidence",
      "crosswalkOrder": 1,
      "safeInterpretation": "Fixture mode remains the deterministic release baseline.",
      "evidenceSurface": "Use the checked-in gate chain evidence label only.",
      "blockedMisread": "Do not treat the term as approval for live provider reads.",
      "evidenceCommands": [
        "pnpm verify:phase37-release-evidence-glossary-crosswalk-gate",
        "pnpm verify:phase28-release-evidence-catalog-gate"
      ]
    }
  ],
  "blockedScopes": {
    "logsIngestion": "blocked"
  },
  "redaction": {
    "rawCommandOutputRetained": false
  }
}
```

The final implementation uses six ordered crosswalk entries:

1. `runtime-term-crosswalk` maps glossary term `fixture-mode` to evidence item `gate-chain-evidence`.
2. `scanner-term-crosswalk` maps glossary term `local-scanner-allowlist` to evidence item `sensitive-boundary-evidence`.
3. `command-term-crosswalk` maps glossary term `command-broker-dangerous-block` to evidence item `troubleshooting-evidence`.
4. `privacy-term-crosswalk` maps glossary term `raw-payload-redaction` to evidence item `sensitive-boundary-evidence`.
5. `metadata-term-crosswalk` maps glossary term `static-release-metadata` to evidence item `static-metadata-evidence`.
6. `handoff-term-crosswalk` maps glossary term `handoff-freshness` to evidence item `handoff-evidence`.

Each item stores only an id, label, glossary term id, evidence catalog item id, numeric crosswalk order, sanitized safe-interpretation text, evidence-surface text, blocked-misread text, and `pnpm verify:*` evidence command labels.

## Generated Settings Metadata

Extend `scripts/generate_phase18_release_readiness_metadata.py` with `--include-evidence-glossary-crosswalk`.

The option requires `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog`.

The generated `releaseReadiness.ts` adds:

- `evidenceGlossaryCrosswalkSchemaVersion`;
- `evidenceGlossaryCrosswalkUpdatedAt`;
- `evidenceGlossaryCrosswalkCountLabel`;
- `evidenceGlossaryCrosswalkItems`.

Each `evidenceGlossaryCrosswalkItems` entry contains:

- `id`;
- `label`;
- `glossaryTermId`;
- `evidenceCatalogItemId`;
- `crosswalkOrder`;
- `safeInterpretation`;
- `evidenceSurface`;
- `blockedMisread`;
- `evidenceCommands`.

## Settings UI

Settings renders a read-only section labeled `发布证据术语交叉索引` inside the existing `发布就绪` panel. It must not add buttons, IPC calls, runtime file reads, shell execution, file export, archive creation, upload behavior, retention changes, external links, local file-open behavior, gate-running actions, FAQ-state persistence, review-state persistence, failure-state persistence, dependency-state persistence, or drill-progress persistence.

## Verification

Add `scripts/verify_phase37_release_evidence_glossary_crosswalk.py` and root script `pnpm verify:phase37-release-evidence-glossary-crosswalk-gate`.

The verifier must:

1. require ADR 0034, this spec, the implementation plan, crosswalk JSON, generator, generated metadata, tests, README, task docs, Phase 28 verifier, Phase 27 verifier, and upstream release metadata files;
2. validate crosswalk schema version, generatedFrom, item order, numeric crosswalk order, required ids, labels, glossary term references, evidence catalog item references, evidence command labels, sanitized safe-interpretation text, sanitized evidence-surface text, sanitized blocked-misread text, blocked scopes, and redaction flags;
3. reject forbidden raw markers such as private paths, raw provider payloads, prompts, logs, scanner contents, adapter stdout/stderr, secrets, CI artifact upload, file export, archive creation, external-link behavior, local file-open behavior, FAQ-state persistence, review-state persistence, failure-state persistence, dependency-state persistence, and drill-progress persistence;
4. run the Phase 37 focused frontend tests;
5. run the generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-evidence-glossary-crosswalk --check`;
6. run upstream `pnpm verify:phase28-release-evidence-catalog-gate`;
7. run `git diff --check`;
8. confirm Phase 18 through Phase 28 gates do not depend on Phase 37;
9. confirm Phase 29 through Phase 36 gates do not depend on Phase 37.

The Phase 37 verifier may temporarily rename the Phase 37 crosswalk JSON while proving Phase 28 independence, so run the Phase 37 pytest wrapper and package gate serially.

## Red Tests

Start Phase 37 with Red tests before implementation:

- `releaseReadiness.test.ts` must expect `evidenceGlossaryCrosswalkSchemaVersion`, `evidenceGlossaryCrosswalkCountLabel`, and ordered glossary crosswalk item ids.
- `SettingsPanel.test.tsx` must expect `发布证据术语交叉索引`, representative crosswalk labels, and no `导出术语交叉索引`, `运行术语交叉索引门禁`, or `记录术语交叉索引状态` action.
- `scripts/tests/test_phase37_release_evidence_glossary_crosswalk.py` must call the future Phase 37 verifier.

Expected Red result: frontend tests fail because generated crosswalk fields and UI are missing, and pytest fails because `scripts/verify_phase37_release_evidence_glossary_crosswalk.py` does not exist.

## Boundary Review

- Phase 37 artifacts are docs, tests, checked-in JSON, generated TypeScript metadata, read-only Settings rendering, package script wiring, and verifier code only.
- The crosswalk stores sanitized labels, glossary term ids, evidence catalog item ids, numeric order, safe interpretation text, evidence surface text, blocked misread text, and gate command labels only.
- No Tauri command, source provider, Command Broker, scanner, retention, CI artifact, export, archive, external-link, file-open, FAQ-state persistence, review-state persistence, failure-state persistence, dependency-state persistence, drill-progress persistence, or runtime behavior changes are required.
- Phase 37 depends on Phase 27 and Phase 28, but Phase 18 through Phase 28 must not depend on Phase 37.
- Phase 29 through Phase 36 must not depend on Phase 37.
