# ClawPerch V5 Phase 36 Release Evidence Gate Reviewer FAQ Design

> Status: Phase 36 post-MVP release-hardening spec
> Scope: checked-in static release evidence gate reviewer FAQ metadata and inert Settings rendering only
> Startup evidence: `git status --short --branch` returned `## codex/phase4-runtime-adapter`; `git branch --show-current` returned `codex/phase4-runtime-adapter`; `git log -1 --oneline` returned `97a2fc2 docs: 记录 Phase 35 发布证据门禁失败分诊状态`.

## Goal

Add a static release evidence gate reviewer FAQ so Settings can show the bounded questions and answers a reviewer should use when reading each Phase 35 gate failure triage row, without adding runtime access, command execution, exports, archives, uploads, external links, local file-open behavior, review-state persistence, drill-progress persistence, dependency-state persistence, or failure-state persistence.

Phase 36 answers a narrow review question: "For each triage row, what sanitized question should the reviewer ask, what is the bounded answer, which checked-in evidence cue is safe, and which action remains blocked?"

## Non-Goals

Phase 36 does not:

- run any `pnpm verify:*` command from the UI;
- add a Tauri command, IPC call, source provider, scanner behavior, Command Broker behavior, or retention behavior;
- read local files from the UI;
- export files or create archives;
- upload CI artifacts;
- open external links or local paths;
- persist FAQ answers, failure state, dependency state, drill progress, review state, prompts, logs, raw provider payloads, raw command output, scanner file contents, or adapter stdout/stderr.

## Inputs

- `docs/release/clawperch-v5-safety-gate-index.json` remains the blocked-scope and redaction source.
- `docs/release/clawperch-v5-release-evidence-gate-failure-triage.json` records six ordered gate failure triage entries.
- `scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --include-evidence-drill-script --include-evidence-gate-dependency-map --include-evidence-gate-failure-triage` generates the current full Settings release-readiness metadata.
- Phase 18 through Phase 35 checks must stay independent from Phase 36 optional metadata.

## Metadata Contract

Create `docs/release/clawperch-v5-release-evidence-gate-reviewer-faq.json`:

```json
{
  "schemaVersion": "clawperch.release-evidence-gate-reviewer-faq.v1",
  "generatedFrom": [
    "docs/release/clawperch-v5-safety-gate-index.json",
    "docs/release/clawperch-v5-release-evidence-gate-failure-triage.json"
  ],
  "updatedAt": "2026-07-31",
  "items": [
    {
      "id": "runtime-gate-reviewer-faq",
      "label": "Runtime gate reviewer FAQ",
      "gateFailureTriageItemId": "runtime-gate-triage",
      "faqOrder": 1,
      "reviewerQuestion": "What should I check when runtime gate triage reports drift?",
      "reviewerAnswer": "Use the static triage row and Phase 8 gate label only.",
      "safeEvidenceCue": "Read the sanitized command label and dependency row id.",
      "blockedAction": "Do not run providers, read raw payloads, or store gate output.",
      "evidenceCommands": [
        "pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate",
        "pnpm verify:phase35-release-evidence-gate-failure-triage-gate"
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

The final implementation uses six ordered FAQ entries:

1. `runtime-gate-reviewer-faq` maps to `runtime-gate-triage`.
2. `scanner-gate-reviewer-faq` maps to `scanner-gate-triage`.
3. `command-gate-reviewer-faq` maps to `command-gate-triage`.
4. `privacy-gate-reviewer-faq` maps to `privacy-gate-triage`.
5. `artifact-gate-reviewer-faq` maps to `artifact-gate-triage`.
6. `handoff-gate-reviewer-faq` maps to `handoff-gate-triage`.

Each item stores only an id, label, triage item id, numeric FAQ order, sanitized reviewer-question text, reviewer-answer text, safe-evidence-cue text, blocked-action text, and `pnpm verify:*` evidence command labels.

## Generated Settings Metadata

Extend `scripts/generate_phase18_release_readiness_metadata.py` with `--include-evidence-gate-reviewer-faq`.

The option requires `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --include-evidence-drill-script --include-evidence-gate-dependency-map --include-evidence-gate-failure-triage`.

The generated `releaseReadiness.ts` adds:

- `gateReviewerFaqSchemaVersion`;
- `gateReviewerFaqUpdatedAt`;
- `gateReviewerFaqCountLabel`;
- `gateReviewerFaqItems`.

Each `gateReviewerFaqItems` entry contains:

- `id`;
- `label`;
- `gateFailureTriageItemId`;
- `faqOrder`;
- `reviewerQuestion`;
- `reviewerAnswer`;
- `safeEvidenceCue`;
- `blockedAction`;
- `evidenceCommands`.

## Settings UI

Settings renders a read-only section labeled `发布证据门禁评审 FAQ` inside the existing `发布就绪` panel. It must not add buttons, IPC calls, runtime file reads, shell execution, file export, archive creation, upload behavior, retention changes, external links, local file-open behavior, gate-running actions, FAQ-answer persistence, failure-state persistence, dependency-state persistence, drill-progress persistence, or review-state persistence.

## Verification

Add `scripts/verify_phase36_release_evidence_gate_reviewer_faq.py` and root script `pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate`.

The verifier must:

1. require ADR 0033, this spec, the implementation plan, FAQ JSON, generator, generated metadata, tests, README, task docs, Phase 35 verifier, Phase 34 verifier, and upstream release metadata files;
2. validate FAQ schema version, generatedFrom, item order, numeric FAQ order, required ids, labels, triage item references, evidence command labels, sanitized reviewer-question text, sanitized reviewer-answer text, sanitized safe-evidence-cue text, sanitized blocked-action text, blocked scopes, and redaction flags;
3. reject forbidden raw markers such as private paths, raw provider payloads, prompts, logs, scanner contents, adapter stdout/stderr, secrets, CI artifact upload, file export, archive creation, external-link behavior, local file-open behavior, FAQ-answer persistence, failure-state persistence, dependency-state persistence, review-state persistence, and drill-progress persistence;
4. run the Phase 36 focused frontend tests;
5. run the generator `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --include-evidence-drill-script --include-evidence-gate-dependency-map --include-evidence-gate-failure-triage --include-evidence-gate-reviewer-faq --check`;
6. run upstream `pnpm verify:phase35-release-evidence-gate-failure-triage-gate`;
7. run `git diff --check`;
8. confirm Phase 18 through Phase 35 gates do not depend on Phase 36.

The Phase 36 verifier may temporarily rename the Phase 36 FAQ JSON while proving Phase 35 independence, so run the Phase 36 pytest wrapper and package gate serially.

## Red Tests

Start Phase 36 with Red tests before implementation:

- `releaseReadiness.test.ts` must expect `gateReviewerFaqSchemaVersion`, `gateReviewerFaqCountLabel`, and ordered gate reviewer FAQ item ids.
- `SettingsPanel.test.tsx` must expect `发布证据门禁评审 FAQ`, representative FAQ labels, and no `导出评审 FAQ`, `运行评审 FAQ 门禁`, or `记录 FAQ 状态` action.
- `scripts/tests/test_phase36_release_evidence_gate_reviewer_faq.py` must call the future Phase 36 verifier.

Expected Red result: frontend tests fail because generated FAQ fields and UI are missing, and pytest fails because `scripts/verify_phase36_release_evidence_gate_reviewer_faq.py` does not exist.

## Boundary Review

- Phase 36 artifacts are docs, tests, checked-in JSON, generated TypeScript metadata, read-only Settings rendering, package script wiring, and verifier code only.
- The FAQ stores sanitized labels, triage item ids, numeric order, question text, answer text, safe evidence cue text, blocked action text, and gate command labels only.
- No Tauri command, source provider, Command Broker, scanner, retention, CI artifact, export, archive, external-link, file-open, FAQ-answer persistence, failure-state persistence, dependency-state persistence, review-state persistence, drill-progress persistence, or runtime behavior changes are required.
- Phase 36 depends on Phase 35, but Phase 18 through Phase 35 must not depend on Phase 36.
