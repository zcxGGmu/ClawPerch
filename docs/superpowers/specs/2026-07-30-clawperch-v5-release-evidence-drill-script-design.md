# ClawPerch V5 Phase 33 Release Evidence Drill Script Design

> Status: Phase 33 post-MVP release-hardening spec
> Scope: checked-in static release evidence drill metadata and inert Settings rendering only
> Startup evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `edb1354 docs: 记录 Phase 32 发布证据升级矩阵状态`.

## Goal

Add a static release evidence drill script so Settings can show a bounded rehearsal sequence for each Phase 32 escalation row, without adding runtime access, command execution, exports, archives, uploads, external links, local file-open behavior, or review-state persistence.

Phase 33 answers a narrow review question: "How should an operator rehearse the existing escalation matrix using only sanitized checked-in evidence labels?"

## Non-Goals

Phase 33 does not:

- run any `pnpm verify:*` command from the UI;
- add a Tauri command, IPC call, source provider, scanner behavior, Command Broker behavior, or retention behavior;
- read local files from the UI;
- export files or create archives;
- upload CI artifacts;
- open external links or local paths;
- persist drill progress, review state, prompts, logs, raw provider payloads, raw command output, scanner file contents, or adapter stdout/stderr.

## Inputs

- `docs/release/clawperch-v5-safety-gate-index.json` remains the blocked-scope and redaction source.
- `docs/release/clawperch-v5-release-evidence-escalation-matrix.json` records six ordered safe escalation entries.
- `scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix` generates the current full Settings release-readiness metadata.
- Phase 18 through Phase 32 checks must stay independent from Phase 33 optional metadata.

## Metadata Contract

Create `docs/release/clawperch-v5-release-evidence-drill-script.json`:

```json
{
  "schemaVersion": "clawperch.release-evidence-drill-script.v1",
  "generatedFrom": [
    "docs/release/clawperch-v5-safety-gate-index.json",
    "docs/release/clawperch-v5-release-evidence-escalation-matrix.json"
  ],
  "updatedAt": "2026-07-30",
  "items": [
    {
      "id": "runtime-evidence-drill",
      "label": "Runtime evidence drill",
      "escalationMatrixItemId": "runtime-evidence-escalation",
      "drillOrder": 1,
      "drillCue": "Read the runtime escalation row and confirm the bounded gate labels before review continues.",
      "expectedOutcome": "Reviewer can explain that runtime evidence stays static and fixture-safe.",
      "evidenceCommands": [
        "pnpm verify:phase33-release-evidence-drill-script-gate",
        "pnpm verify:phase32-release-evidence-escalation-matrix-gate"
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

The final implementation uses six ordered drill entries:

1. `runtime-evidence-drill` maps to `runtime-evidence-escalation`.
2. `scanner-evidence-drill` maps to `scanner-evidence-escalation`.
3. `command-evidence-drill` maps to `command-evidence-escalation`.
4. `privacy-evidence-drill` maps to `privacy-evidence-escalation`.
5. `artifact-evidence-drill` maps to `artifact-evidence-escalation`.
6. `handoff-evidence-drill` maps to `handoff-evidence-escalation`.

Each item stores only an id, label, escalation matrix item id, drill order, sanitized drill cue text, expected outcome text, and `pnpm verify:*` command labels.

## Generated Settings Metadata

Extend `scripts/generate_phase18_release_readiness_metadata.py` with `--include-evidence-drill-script`.

The option requires `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix`.

The generated `releaseReadiness.ts` adds:

- `drillScriptSchemaVersion`;
- `drillScriptUpdatedAt`;
- `drillScriptCountLabel`;
- `drillScriptItems`.

Each `drillScriptItems` entry contains:

- `id`;
- `label`;
- `escalationMatrixItemId`;
- `drillOrder`;
- `drillCue`;
- `expectedOutcome`;
- `evidenceCommands`.

## Settings UI

Settings renders a read-only section labeled `发布证据演练脚本` inside the existing `发布就绪` panel. It must not add buttons, IPC calls, runtime file reads, shell execution, file export, archive creation, upload behavior, retention changes, external links, local file open behavior, gate-running actions, drill-progress persistence, or review-state persistence.

## Verification

Add `scripts/verify_phase33_release_evidence_drill_script.py` and root script `pnpm verify:phase33-release-evidence-drill-script-gate`.

The verifier must:

1. require ADR 0030, this spec, the implementation plan, drill script JSON, generator, generated metadata, tests, README, task docs, Phase 32 verifier, Phase 31 verifier, and upstream release metadata files;
2. validate drill script schema version, generatedFrom, item order, numeric drill order, required ids, labels, escalation matrix item references, sanitized drill cue text, sanitized expected outcome text, `pnpm verify:*` gate labels, blocked scopes, and redaction flags;
3. reject forbidden raw markers such as private paths, raw provider payloads, prompts, logs, scanner contents, adapter stdout/stderr, secrets, CI artifact upload, file export, archive creation, external-link behavior, local file-open behavior, review-state persistence, and drill-progress persistence;
4. run the Phase 33 focused frontend tests;
5. run the generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --include-evidence-drill-script --check`;
6. run upstream `pnpm verify:phase32-release-evidence-escalation-matrix-gate`;
7. run `git diff --check`;
8. confirm Phase 18 through Phase 32 gates do not depend on Phase 33.

The Phase 33 verifier may temporarily rename the Phase 33 drill script JSON while proving Phase 32 independence, so run the Phase 33 pytest wrapper and package gate serially.

## Red Tests

Start Phase 33 with Red tests before implementation:

- `releaseReadiness.test.ts` must expect `drillScriptSchemaVersion`, `drillScriptCountLabel`, and ordered drill script item ids.
- `SettingsPanel.test.tsx` must expect `发布证据演练脚本`, representative drill labels, and no `导出演练脚本`, `运行演练门禁`, or `记录演练进度` action.
- `scripts/tests/test_phase33_release_evidence_drill_script.py` must call the future Phase 33 verifier.

Expected Red result: frontend tests fail because generated drill script fields and UI are missing, and pytest fails because `scripts/verify_phase33_release_evidence_drill_script.py` does not exist.

## Boundary Review

- Phase 33 artifacts are docs, tests, checked-in JSON, generated TypeScript metadata, read-only Settings rendering, package script wiring, and verifier code only.
- The drill script stores sanitized labels, escalation matrix item ids, numeric order, cue text, expected outcome text, and `pnpm verify:*` command labels only.
- No Tauri command, source provider, Command Broker, scanner, retention, CI artifact, export, archive, external-link, file-open, review-state persistence, drill-progress persistence, or runtime behavior changes are required.
- Phase 33 depends on Phase 32, but Phase 18 through Phase 32 must not depend on Phase 33.
