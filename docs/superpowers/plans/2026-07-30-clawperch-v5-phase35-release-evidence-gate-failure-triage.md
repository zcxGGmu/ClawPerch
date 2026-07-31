# ClawPerch V5 Phase 35 Release Evidence Gate Failure Triage Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a sanitized static release evidence gate failure triage guide and render it in Settings without enabling runtime/source/command/scanner/retention/export/archive/external-link/local-file-open, review-state, drill-progress, dependency-state, failure-state, or gate-running behavior.

**Architecture:** Keep the existing release readiness JSON files as checked-in sources. Add a checked-in gate failure triage JSON after the Phase 34 dependency map, extend the existing offline generator with an optional evidence-gate-failure-triage mode, render read-only triage rows in Settings, and add a Phase 35 verifier that calls the upstream Phase 34 gate while preventing circular dependencies.

**Tech Stack:** Python 3 stdlib, TypeScript, React Testing Library/Vitest, pnpm package scripts, Markdown planning/status docs.

---

## File Structure

- Create: `docs/architecture/adr-0032-release-evidence-gate-failure-triage.md`
- Create: `docs/superpowers/specs/2026-07-30-clawperch-v5-release-evidence-gate-failure-triage-design.md`
- Create: `docs/superpowers/plans/2026-07-30-clawperch-v5-phase35-release-evidence-gate-failure-triage.md`
- Create: `docs/release/clawperch-v5-release-evidence-gate-failure-triage.json`
- Create: `scripts/verify_phase35_release_evidence_gate_failure_triage.py`
- Create: `scripts/tests/test_phase35_release_evidence_gate_failure_triage.py`
- Modify: `scripts/generate_phase18_release_readiness_metadata.py`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.ts`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.test.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.test.tsx`
- Modify: `package.json`
- Modify: `README.md`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

## Guardrails

- Do not add Tauri commands, IPC calls, provider reads, scanner access, Command Broker behavior, or retention behavior.
- Do not add Settings actions that run gates, create reports, export triage guides, open links, open local files, or record failure state.
- Do not add exports, archives, uploads, external links, local file-open behavior, localStorage/sessionStorage, review-state persistence, drill-progress persistence, dependency-state persistence, or failure-state persistence.
- Keep Phase 18 through Phase 34 generator and gate checks independent from optional Phase 35 metadata.
- Run Phase 35 pytest and the Phase 35 package gate serially because the verifier will temporarily rename the triage JSON while proving Phase 34 independence.

### Task 1: Planning and Red Tests

**Files:**
- Create: `docs/architecture/adr-0032-release-evidence-gate-failure-triage.md`
- Create: `docs/superpowers/specs/2026-07-30-clawperch-v5-release-evidence-gate-failure-triage-design.md`
- Create: `docs/superpowers/plans/2026-07-30-clawperch-v5-phase35-release-evidence-gate-failure-triage.md`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.test.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.test.tsx`
- Create: `scripts/tests/test_phase35_release_evidence_gate_failure_triage.py`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`

- [ ] **Step 1: Write ADR, spec, and implementation plan**

Document the static gate failure triage scope, rejected clickable action/state alternatives, blocked capabilities, exact metadata contract, Settings inertness, Red tests, and final verification chain.

- [ ] **Step 2: Add releaseReadiness Red assertions**

Add assertions that `releaseReadiness.gateFailureTriageSchemaVersion` equals `clawperch.release-evidence-gate-failure-triage.v1`, `gateFailureTriageCountLabel` equals `失败分诊 6 项`, and `gateFailureTriageItems` use the exact ordered ids:

```ts
[
  "runtime-gate-triage",
  "scanner-gate-triage",
  "command-gate-triage",
  "privacy-gate-triage",
  "artifact-gate-triage",
  "handoff-gate-triage",
]
```

- [ ] **Step 3: Add SettingsPanel Red assertions**

Add assertions that Settings renders `发布证据门禁失败分诊`, `失败分诊 6 项`, `Runtime gate triage`, `Privacy gate triage`, and does not render `导出失败分诊`, `运行失败分诊门禁`, or `记录失败状态` buttons.

- [ ] **Step 4: Add pytest wrapper for the future Phase 35 verifier**

```python
from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VERIFIER = ROOT / "scripts" / "verify_phase35_release_evidence_gate_failure_triage.py"


def test_phase35_release_evidence_gate_failure_triage_runs() -> None:
    completed = subprocess.run(
        ["python3", str(VERIFIER)],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )

    assert completed.returncode == 0, completed.stdout + completed.stderr
```

- [ ] **Step 5: Run Red tests and confirm expected failure**

Run:

```bash
pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel
python3 -m pytest scripts/tests/test_phase35_release_evidence_gate_failure_triage.py -q
```

Expected: frontend tests fail because triage metadata/UI are missing; pytest fails because the Phase 35 verifier does not exist.

- [ ] **Step 6: Commit planning and Red checkpoint**

```bash
git add docs/architecture/adr-0032-release-evidence-gate-failure-triage.md docs/superpowers/specs/2026-07-30-clawperch-v5-release-evidence-gate-failure-triage-design.md docs/superpowers/plans/2026-07-30-clawperch-v5-phase35-release-evidence-gate-failure-triage.md apps/desktop/src/features/settings/releaseReadiness.test.ts apps/desktop/src/features/settings/SettingsPanel.test.tsx scripts/tests/test_phase35_release_evidence_gate_failure_triage.py tasks/todo.md tasks/clawperch-v5-development-checklist.md
git commit -m "docs: 规划 Phase 35 发布证据门禁失败分诊"
```

Expected: commit succeeds and intentionally leaves Phase 35 Red tests failing until implementation starts.

### Task 2: Static Triage Metadata and Settings Rendering

**Files:**
- Create: `docs/release/clawperch-v5-release-evidence-gate-failure-triage.json`
- Modify: `scripts/generate_phase18_release_readiness_metadata.py`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx`

- [ ] **Step 1: Add the sanitized triage JSON**

Create six ordered triage items with ids `runtime-gate-triage`, `scanner-gate-triage`, `command-gate-triage`, `privacy-gate-triage`, `artifact-gate-triage`, and `handoff-gate-triage`. Use sanitized failure symptoms, first safe checks, escalation cues, blocked responses, dependency map item ids, triage order numbers, and `pnpm verify:*` command labels only.

- [ ] **Step 2: Extend the offline metadata generator**

Add `--include-evidence-gate-failure-triage`. It requires `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --include-evidence-drill-script --include-evidence-gate-dependency-map`, reads the triage JSON, validates schema/order/labels/dependency references/triage order/evidence commands/blocked scopes/redaction flags, and renders triage fields into `releaseReadiness.ts`.

- [ ] **Step 3: Render read-only Settings triage guide**

Add an inert `发布证据门禁失败分诊` section under the existing release-readiness panel. Render labels, dependency map item ids, triage order, failure symptom, first safe check, escalation cue, blocked response, and evidence command labels as text only.

- [ ] **Step 4: Regenerate metadata**

Run:

```bash
python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --include-evidence-drill-script --include-evidence-gate-dependency-map --include-evidence-gate-failure-triage
```

Expected: `releaseReadiness.ts` includes Phase 35 source comments, interfaces, count labels, and six triage rows.

### Task 3: Phase 35 Verifier and Documentation

**Files:**
- Create: `scripts/verify_phase35_release_evidence_gate_failure_triage.py`
- Modify: `package.json`
- Modify: `README.md`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Add package script**

Add:

```json
"verify:phase35-release-evidence-gate-failure-triage-gate": "python3 scripts/verify_phase35_release_evidence_gate_failure_triage.py"
```

- [ ] **Step 2: Implement the Phase 35 verifier**

The verifier checks required files, triage schema, item order, numeric triage order, dependency map item references, evidence command labels, blocked scopes, redaction flags, generated metadata sync, Settings inertness, README/status docs, Phase 34 upstream gate, no Phase 18/19/20/21/22/23/24/25/26/27/28/29/30/31/32/33/34 circular dependency, Phase 34 generator independence, and `git diff --check`.

- [ ] **Step 3: Document Phase 35 in README**

Add a `### Phase 35 Release Evidence Gate Failure Triage` section with the root gate command and blocked-scope summary.

- [ ] **Step 4: Update handoff docs**

Record planning/Red checkpoint, implementation scope, Red evidence, Green evidence, unchanged blocked scopes, serial gate note, and next-startup prompt.

- [ ] **Step 5: Run Green Phase 35 verification**

Run serially:

```bash
pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel
python3 -m pytest scripts/tests/test_phase35_release_evidence_gate_failure_triage.py -q
pnpm verify:phase35-release-evidence-gate-failure-triage-gate
```

Expected: all pass. The Phase 35 gate calls upstream Phase 34.

### Task 4: Final Verification and Checkpoint

**Files:**
- All files modified in Tasks 1-3.

- [ ] **Step 1: Run final verification chain**

Run serially:

```bash
python3 -m pytest scripts/tests/test_phase35_release_evidence_gate_failure_triage.py -q
pnpm verify:phase35-release-evidence-gate-failure-triage-gate
pnpm verify:phase13-ci-safety-refresh-gate
pnpm verify:phase12-safety-manifest-gate
pnpm verify:phase11-age-retention-gate
pnpm verify:phase10-ci-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
pnpm --filter @clawperch/desktop typecheck
python3 -m py_compile scripts/generate_phase18_release_readiness_metadata.py scripts/verify_phase35_release_evidence_gate_failure_triage.py
pnpm verify:sensitive
git diff --check
```

Expected: all commands pass. The Phase 35 gate also runs Phase 34/33/32/31/30/29/28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.

- [ ] **Step 2: Inspect boundary diff**

Inspect the diff for Tauri command additions, source reads, Command Broker changes, scanner expansion, retention changes, raw output/payload retention, CI artifact upload, export/archive behavior, external-link behavior, local file-open behavior, review-state persistence, drill-progress persistence, dependency-state persistence, failure-state persistence, or non-inert Settings actions.

- [ ] **Step 3: Commit implementation checkpoint**

```bash
git add docs/release/clawperch-v5-release-evidence-gate-failure-triage.json scripts/generate_phase18_release_readiness_metadata.py apps/desktop/src/features/settings/releaseReadiness.ts apps/desktop/src/features/settings/SettingsPanel.tsx scripts/verify_phase35_release_evidence_gate_failure_triage.py package.json README.md tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "feat: 添加 Phase 35 发布证据门禁失败分诊"
```

Expected: commit succeeds after verification.

## Exit Criteria

- [ ] ADR 0032, Phase 35 spec, and Phase 35 plan exist and contain no unresolved drafting markers.
- [ ] Red tests fail for the expected missing triage metadata/UI/verifier reasons before implementation.
- [ ] `docs/release/clawperch-v5-release-evidence-gate-failure-triage.json` contains sanitized triage rows only.
- [ ] Generated Settings metadata and Settings UI render `发布证据门禁失败分诊` as read-only text.
- [ ] `pnpm verify:phase35-release-evidence-gate-failure-triage-gate` passes and calls the upstream Phase 34 gate.
- [ ] Phase 35 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local-file-open behavior, review-state persistence, drill-progress persistence, dependency-state persistence, failure-state persistence, or any runtime capability.
