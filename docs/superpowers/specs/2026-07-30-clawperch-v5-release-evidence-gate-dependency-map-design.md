# ClawPerch V5 Phase 34 Release Evidence Gate Dependency Map Design

> Status: Phase 34 post-MVP release-hardening spec
> Scope: checked-in static release evidence gate dependency metadata and inert Settings rendering only
> Startup evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `14da05a docs: 记录 Phase 33 发布证据演练脚本状态`.

## Goal

Add a static release evidence gate dependency map so Settings can show how each Phase 33 drill row depends on existing bounded gate labels, without adding runtime access, command execution, exports, archives, uploads, external links, local file-open behavior, review-state persistence, drill-progress persistence, or dependency-state persistence.

Phase 34 answers a narrow review question: "Which existing gate labels protect each release evidence drill row, and which upstream dependencies must stay independent?"

## Non-Goals

Phase 34 does not:

- run any `pnpm verify:*` command from the UI;
- add a Tauri command, IPC call, source provider, scanner behavior, Command Broker behavior, or retention behavior;
- read local files from the UI;
- export files or create archives;
- upload CI artifacts;
- open external links or local paths;
- persist dependency state, drill progress, review state, prompts, logs, raw provider payloads, raw command output, scanner file contents, or adapter stdout/stderr.

## Inputs

- `docs/release/clawperch-v5-safety-gate-index.json` remains the blocked-scope and redaction source.
- `docs/release/clawperch-v5-release-evidence-drill-script.json` records six ordered safe drill entries.
- `scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --include-evidence-drill-script` generates the current full Settings release-readiness metadata.
- Phase 18 through Phase 33 checks must stay independent from Phase 34 optional metadata.

## Metadata Contract

Create `docs/release/clawperch-v5-release-evidence-gate-dependency-map.json`:

```json
{
  "schemaVersion": "clawperch.release-evidence-gate-dependency-map.v1",
  "generatedFrom": [
    "docs/release/clawperch-v5-safety-gate-index.json",
    "docs/release/clawperch-v5-release-evidence-drill-script.json"
  ],
  "updatedAt": "2026-07-30",
  "items": [
    {
      "id": "runtime-gate-dependency",
      "label": "Runtime gate dependency",
      "drillScriptItemId": "runtime-evidence-drill",
      "gateOrder": 1,
      "primaryGateCommand": "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
      "upstreamGateCommands": [
        "pnpm verify:phase33-release-evidence-drill-script-gate",
        "pnpm verify:phase32-release-evidence-escalation-matrix-gate",
        "pnpm verify:phase8-release-gate"
      ],
      "dependencyCheck": "Confirm runtime drill evidence is protected by static drill and read-only real-source gates.",
      "isolationBoundary": "Settings shows command labels only and does not run gates or store output."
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

The final implementation uses six ordered dependency entries:

1. `runtime-gate-dependency` maps to `runtime-evidence-drill`.
2. `scanner-gate-dependency` maps to `scanner-evidence-drill`.
3. `command-gate-dependency` maps to `command-evidence-drill`.
4. `privacy-gate-dependency` maps to `privacy-evidence-drill`.
5. `artifact-gate-dependency` maps to `artifact-evidence-drill`.
6. `handoff-gate-dependency` maps to `handoff-evidence-drill`.

Each item stores only an id, label, drill script item id, numeric gate order, one `pnpm verify:*` primary gate command label, upstream `pnpm verify:*` command labels, dependency-check text, and isolation-boundary text.

## Generated Settings Metadata

Extend `scripts/generate_phase18_release_readiness_metadata.py` with `--include-evidence-gate-dependency-map`.

The option requires `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --include-evidence-drill-script`.

The generated `releaseReadiness.ts` adds:

- `gateDependencyMapSchemaVersion`;
- `gateDependencyMapUpdatedAt`;
- `gateDependencyMapCountLabel`;
- `gateDependencyMapItems`.

Each `gateDependencyMapItems` entry contains:

- `id`;
- `label`;
- `drillScriptItemId`;
- `gateOrder`;
- `primaryGateCommand`;
- `upstreamGateCommands`;
- `dependencyCheck`;
- `isolationBoundary`.

## Settings UI

Settings renders a read-only section labeled `发布证据门禁依赖图` inside the existing `发布就绪` panel. It must not add buttons, IPC calls, runtime file reads, shell execution, file export, archive creation, upload behavior, retention changes, external links, local file-open behavior, gate-running actions, dependency-state persistence, drill-progress persistence, or review-state persistence.

## Verification

Add `scripts/verify_phase34_release_evidence_gate_dependency_map.py` and root script `pnpm verify:phase34-release-evidence-gate-dependency-map-gate`.

The verifier must:

1. require ADR 0031, this spec, the implementation plan, dependency map JSON, generator, generated metadata, tests, README, task docs, Phase 33 verifier, Phase 32 verifier, and upstream release metadata files;
2. validate dependency map schema version, generatedFrom, item order, numeric gate order, required ids, labels, drill script item references, primary gate labels, upstream gate labels, sanitized dependency-check text, sanitized isolation-boundary text, blocked scopes, and redaction flags;
3. reject forbidden raw markers such as private paths, raw provider payloads, prompts, logs, scanner contents, adapter stdout/stderr, secrets, CI artifact upload, file export, archive creation, external-link behavior, local file-open behavior, dependency-state persistence, review-state persistence, and drill-progress persistence;
4. run the Phase 34 focused frontend tests;
5. run the generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --include-evidence-drill-script --include-evidence-gate-dependency-map --check`;
6. run upstream `pnpm verify:phase33-release-evidence-drill-script-gate`;
7. run `git diff --check`;
8. confirm Phase 18 through Phase 33 gates do not depend on Phase 34.

The Phase 34 verifier may temporarily rename the Phase 34 dependency map JSON while proving Phase 33 independence, so run the Phase 34 pytest wrapper and package gate serially.

## Red Tests

Start Phase 34 with Red tests before implementation:

- `releaseReadiness.test.ts` must expect `gateDependencyMapSchemaVersion`, `gateDependencyMapCountLabel`, and ordered gate dependency item ids.
- `SettingsPanel.test.tsx` must expect `发布证据门禁依赖图`, representative dependency labels, and no `导出依赖图`, `运行依赖门禁`, or `记录依赖状态` action.
- `scripts/tests/test_phase34_release_evidence_gate_dependency_map.py` must call the future Phase 34 verifier.

Expected Red result: frontend tests fail because generated dependency map fields and UI are missing, and pytest fails because `scripts/verify_phase34_release_evidence_gate_dependency_map.py` does not exist.

## Boundary Review

- Phase 34 artifacts are docs, tests, checked-in JSON, generated TypeScript metadata, read-only Settings rendering, package script wiring, and verifier code only.
- The dependency map stores sanitized labels, drill script item ids, numeric order, gate command labels, dependency-check text, and isolation-boundary text only.
- No Tauri command, source provider, Command Broker, scanner, retention, CI artifact, export, archive, external-link, file-open, dependency-state persistence, review-state persistence, drill-progress persistence, or runtime behavior changes are required.
- Phase 34 depends on Phase 33, but Phase 18 through Phase 33 must not depend on Phase 34.
