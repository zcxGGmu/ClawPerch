# ClawPerch V5 Phase 35 Release Evidence Gate Failure Triage Design

> Status: Phase 35 post-MVP release-hardening spec
> Scope: checked-in static release evidence gate failure triage metadata and inert Settings rendering only
> Startup evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `a9fdaf6 docs: 记录 Phase 34 发布证据门禁依赖图状态`.

## Goal

Add a static release evidence gate failure triage guide so Settings can show how each Phase 34 gate dependency row should be safely triaged when a release evidence gate fails, without adding runtime access, command execution, exports, archives, uploads, external links, local file-open behavior, review-state persistence, drill-progress persistence, dependency-state persistence, or failure-state persistence.

Phase 35 answers a narrow review question: "When a dependency map gate row fails, what sanitized symptom, first safe check, escalation cue, and blocked response should the reviewer use?"

## Non-Goals

Phase 35 does not:

- run any `pnpm verify:*` command from the UI;
- add a Tauri command, IPC call, source provider, scanner behavior, Command Broker behavior, or retention behavior;
- read local files from the UI;
- export files or create archives;
- upload CI artifacts;
- open external links or local paths;
- persist failure state, dependency state, drill progress, review state, prompts, logs, raw provider payloads, raw command output, scanner file contents, or adapter stdout/stderr.

## Inputs

- `docs/release/clawperch-v5-safety-gate-index.json` remains the blocked-scope and redaction source.
- `docs/release/clawperch-v5-release-evidence-gate-dependency-map.json` records six ordered gate dependency entries.
- `scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --include-evidence-drill-script --include-evidence-gate-dependency-map` generates the current full Settings release-readiness metadata.
- Phase 18 through Phase 34 checks must stay independent from Phase 35 optional metadata.

## Metadata Contract

Create `docs/release/clawperch-v5-release-evidence-gate-failure-triage.json`:

```json
{
  "schemaVersion": "clawperch.release-evidence-gate-failure-triage.v1",
  "generatedFrom": [
    "docs/release/clawperch-v5-safety-gate-index.json",
    "docs/release/clawperch-v5-release-evidence-gate-dependency-map.json"
  ],
  "updatedAt": "2026-07-30",
  "items": [
    {
      "id": "runtime-gate-triage",
      "label": "Runtime gate triage",
      "gateDependencyMapItemId": "runtime-gate-dependency",
      "triageOrder": 1,
      "failureSymptom": "Runtime evidence gate dependency reports static metadata drift.",
      "firstSafeCheck": "Compare the Phase 34 dependency row and Phase 8 gate label without reading runtime payloads.",
      "escalationCue": "Escalate with the dependency row id and sanitized gate label only.",
      "blockedResponse": "Do not run runtime providers, read raw payloads, or store gate output.",
      "evidenceCommands": [
        "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
        "pnpm verify:phase34-release-evidence-gate-dependency-map-gate"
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

The final implementation uses six ordered triage entries:

1. `runtime-gate-triage` maps to `runtime-gate-dependency`.
2. `scanner-gate-triage` maps to `scanner-gate-dependency`.
3. `command-gate-triage` maps to `command-gate-dependency`.
4. `privacy-gate-triage` maps to `privacy-gate-dependency`.
5. `artifact-gate-triage` maps to `artifact-gate-dependency`.
6. `handoff-gate-triage` maps to `handoff-gate-dependency`.

Each item stores only an id, label, dependency map item id, numeric triage order, sanitized failure-symptom text, first-safe-check text, escalation-cue text, blocked-response text, and `pnpm verify:*` evidence command labels.

## Generated Settings Metadata

Extend `scripts/generate_phase18_release_readiness_metadata.py` with `--include-evidence-gate-failure-triage`.

The option requires `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --include-evidence-drill-script --include-evidence-gate-dependency-map`.

The generated `releaseReadiness.ts` adds:

- `gateFailureTriageSchemaVersion`;
- `gateFailureTriageUpdatedAt`;
- `gateFailureTriageCountLabel`;
- `gateFailureTriageItems`.

Each `gateFailureTriageItems` entry contains:

- `id`;
- `label`;
- `gateDependencyMapItemId`;
- `triageOrder`;
- `failureSymptom`;
- `firstSafeCheck`;
- `escalationCue`;
- `blockedResponse`;
- `evidenceCommands`.

## Settings UI

Settings renders a read-only section labeled `发布证据门禁失败分诊` inside the existing `发布就绪` panel. It must not add buttons, IPC calls, runtime file reads, shell execution, file export, archive creation, upload behavior, retention changes, external links, local file-open behavior, gate-running actions, failure-state persistence, dependency-state persistence, drill-progress persistence, or review-state persistence.

## Verification

Add `scripts/verify_phase35_release_evidence_gate_failure_triage.py` and root script `pnpm verify:phase35-release-evidence-gate-failure-triage-gate`.

The verifier must:

1. require ADR 0032, this spec, the implementation plan, triage JSON, generator, generated metadata, tests, README, task docs, Phase 34 verifier, Phase 33 verifier, and upstream release metadata files;
2. validate triage schema version, generatedFrom, item order, numeric triage order, required ids, labels, dependency map item references, evidence command labels, sanitized failure-symptom text, sanitized first-safe-check text, sanitized escalation-cue text, sanitized blocked-response text, blocked scopes, and redaction flags;
3. reject forbidden raw markers such as private paths, raw provider payloads, prompts, logs, scanner contents, adapter stdout/stderr, secrets, CI artifact upload, file export, archive creation, external-link behavior, local file-open behavior, failure-state persistence, dependency-state persistence, review-state persistence, and drill-progress persistence;
4. run the Phase 35 focused frontend tests;
5. run the generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --include-evidence-drill-script --include-evidence-gate-dependency-map --include-evidence-gate-failure-triage --check`;
6. run upstream `pnpm verify:phase34-release-evidence-gate-dependency-map-gate`;
7. run `git diff --check`;
8. confirm Phase 18 through Phase 34 gates do not depend on Phase 35.

The Phase 35 verifier may temporarily rename the Phase 35 triage JSON while proving Phase 34 independence, so run the Phase 35 pytest wrapper and package gate serially.

## Red Tests

Start Phase 35 with Red tests before implementation:

- `releaseReadiness.test.ts` must expect `gateFailureTriageSchemaVersion`, `gateFailureTriageCountLabel`, and ordered gate failure triage item ids.
- `SettingsPanel.test.tsx` must expect `发布证据门禁失败分诊`, representative triage labels, and no `导出失败分诊`, `运行失败分诊门禁`, or `记录失败状态` action.
- `scripts/tests/test_phase35_release_evidence_gate_failure_triage.py` must call the future Phase 35 verifier.

Expected Red result: frontend tests fail because generated triage fields and UI are missing, and pytest fails because `scripts/verify_phase35_release_evidence_gate_failure_triage.py` does not exist.

## Boundary Review

- Phase 35 artifacts are docs, tests, checked-in JSON, generated TypeScript metadata, read-only Settings rendering, package script wiring, and verifier code only.
- The triage guide stores sanitized labels, dependency map item ids, numeric order, failure-symptom text, first-safe-check text, escalation-cue text, blocked-response text, and gate command labels only.
- No Tauri command, source provider, Command Broker, scanner, retention, CI artifact, export, archive, external-link, file-open, failure-state persistence, dependency-state persistence, review-state persistence, drill-progress persistence, or runtime behavior changes are required.
- Phase 35 depends on Phase 34, but Phase 18 through Phase 34 must not depend on Phase 35.
