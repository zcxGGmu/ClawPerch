# ClawPerch V5 Phase 33 Release Evidence Drill Script Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a sanitized static release evidence drill script and render it in Settings without enabling runtime/source/command/scanner/retention/export/archive/external-link/local-file-open, review-state, or drill-progress behavior.

**Architecture:** Keep the existing release readiness JSON files as checked-in sources. Add a checked-in drill script JSON, extend the existing offline generator with an optional evidence-drill-script mode after the escalation matrix, render read-only drill rows in Settings, and add a Phase 33 verifier that calls the upstream Phase 32 gate while preventing circular dependencies.

**Tech Stack:** Python 3 stdlib, TypeScript, React Testing Library/Vitest, pnpm package scripts, Markdown planning/status docs.

---

## File Structure

- Create: `docs/architecture/adr-0030-release-evidence-drill-script.md`
- Create: `docs/superpowers/specs/2026-07-30-clawperch-v5-release-evidence-drill-script-design.md`
- Create: `docs/superpowers/plans/2026-07-30-clawperch-v5-phase33-release-evidence-drill-script.md`
- Create: `docs/release/clawperch-v5-release-evidence-drill-script.json`
- Create: `scripts/verify_phase33_release_evidence_drill_script.py`
- Create: `scripts/tests/test_phase33_release_evidence_drill_script.py`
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
- Do not add Settings actions that run gates, create reports, or record drill progress.
- Do not add exports, archives, uploads, external links, local file-open behavior, localStorage/sessionStorage, or review-state persistence.
- Keep Phase 18 through Phase 32 generator and gate checks independent from optional Phase 33 metadata.
- Run Phase 33 pytest and the Phase 33 package gate serially because the verifier will temporarily rename the drill script JSON while proving Phase 32 independence.

### Task 1: Planning and Red Tests

**Files:**
- Create: `docs/architecture/adr-0030-release-evidence-drill-script.md`
- Create: `docs/superpowers/specs/2026-07-30-clawperch-v5-release-evidence-drill-script-design.md`
- Create: `docs/superpowers/plans/2026-07-30-clawperch-v5-phase33-release-evidence-drill-script.md`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.test.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.test.tsx`
- Create: `scripts/tests/test_phase33_release_evidence_drill_script.py`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`

- [ ] **Step 1: Write ADR, spec, and implementation plan**

Document the static drill script scope, rejected interactive/report alternatives, blocked capabilities, exact metadata contract, Settings inertness, Red tests, and final verification chain.

- [ ] **Step 2: Add releaseReadiness Red assertions**

Add assertions that `releaseReadiness.drillScriptSchemaVersion` equals `clawperch.release-evidence-drill-script.v1`, `drillScriptCountLabel` equals `演练脚本 6 项`, and `drillScriptItems` use the exact ordered ids:

```ts
[
  "runtime-evidence-drill",
  "scanner-evidence-drill",
  "command-evidence-drill",
  "privacy-evidence-drill",
  "artifact-evidence-drill",
  "handoff-evidence-drill",
]
```

- [ ] **Step 3: Add SettingsPanel Red assertions**

Add assertions that Settings renders `发布证据演练脚本`, `演练脚本 6 项`, `Runtime evidence drill`, `Privacy evidence drill`, and does not render `导出演练脚本`, `运行演练门禁`, or `记录演练进度` buttons.

- [ ] **Step 4: Add pytest wrapper for the future Phase 33 verifier**

```python
from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VERIFIER = ROOT / "scripts" / "verify_phase33_release_evidence_drill_script.py"


def test_phase33_release_evidence_drill_script_runs() -> None:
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
python3 -m pytest scripts/tests/test_phase33_release_evidence_drill_script.py -q
```

Expected: frontend tests fail because drill script metadata/UI are missing; pytest fails because the Phase 33 verifier does not exist.

- [ ] **Step 6: Commit planning and Red checkpoint**

```bash
git add docs/architecture/adr-0030-release-evidence-drill-script.md docs/superpowers/specs/2026-07-30-clawperch-v5-release-evidence-drill-script-design.md docs/superpowers/plans/2026-07-30-clawperch-v5-phase33-release-evidence-drill-script.md apps/desktop/src/features/settings/releaseReadiness.test.ts apps/desktop/src/features/settings/SettingsPanel.test.tsx scripts/tests/test_phase33_release_evidence_drill_script.py tasks/todo.md tasks/clawperch-v5-development-checklist.md
git commit -m "docs: 规划 Phase 33 发布证据演练脚本"
```

Expected: commit succeeds and intentionally leaves Phase 33 Red tests failing until implementation starts.

### Task 2: Static Drill Metadata and Settings Rendering

**Files:**
- Create: `docs/release/clawperch-v5-release-evidence-drill-script.json`
- Modify: `scripts/generate_phase18_release_readiness_metadata.py`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx`

- [ ] **Step 1: Add the sanitized drill script JSON**

Create six ordered drill script items with ids `runtime-evidence-drill`, `scanner-evidence-drill`, `command-evidence-drill`, `privacy-evidence-drill`, `artifact-evidence-drill`, and `handoff-evidence-drill`. Use sanitized drill cues, expected outcomes, escalation matrix item ids, drill order numbers, and `pnpm verify:*` labels only.

- [ ] **Step 2: Extend the offline metadata generator**

Add `--include-evidence-drill-script`. It requires `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix`, reads the drill script JSON, validates schema/order/labels/escalation references/drill order/gate commands/blocked scopes/redaction flags, and renders drill script fields into `releaseReadiness.ts`.

- [ ] **Step 3: Render read-only Settings drill script**

Add an inert `发布证据演练脚本` section under the existing release-readiness panel. Render labels, escalation matrix item ids, drill order, drill cues, expected outcomes, and gate command labels as text only.

- [ ] **Step 4: Regenerate metadata**

Run:

```bash
python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --include-evidence-drill-script
```

Expected: `releaseReadiness.ts` includes Phase 33 source comments, interfaces, count labels, and six drill rows.

### Task 3: Phase 33 Verifier and Documentation

**Files:**
- Create: `scripts/verify_phase33_release_evidence_drill_script.py`
- Modify: `package.json`
- Modify: `README.md`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Add package script**

Add:

```json
"verify:phase33-release-evidence-drill-script-gate": "python3 scripts/verify_phase33_release_evidence_drill_script.py"
```

- [ ] **Step 2: Implement the Phase 33 verifier**

The verifier checks required files, drill script schema, item order, numeric drill order, escalation matrix item references, gate labels, blocked scopes, redaction flags, generated metadata sync, Settings inertness, README/status docs, Phase 32 upstream gate, no Phase 18/19/20/21/22/23/24/25/26/27/28/29/30/31/32 circular dependency, Phase 32 generator independence, and `git diff --check`.

- [ ] **Step 3: Document Phase 33 in README**

Add a `### Phase 33 Release Evidence Drill Script` section with the root gate command and blocked-scope summary.

- [ ] **Step 4: Update handoff docs**

Record planning/Red checkpoint, implementation scope, Red evidence, Green evidence, unchanged blocked scopes, and next-startup prompt.

- [ ] **Step 5: Run Green Phase 33 verification**

Run serially:

```bash
pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel
python3 -m pytest scripts/tests/test_phase33_release_evidence_drill_script.py -q
pnpm verify:phase33-release-evidence-drill-script-gate
```

Expected: all pass. The Phase 33 gate calls upstream Phase 32.

### Task 4: Final Verification and Checkpoint

**Files:**
- All files modified in Tasks 1-3.

- [ ] **Step 1: Run final verification chain**

Run serially:

```bash
python3 -m pytest scripts/tests/test_phase33_release_evidence_drill_script.py -q
pnpm verify:phase33-release-evidence-drill-script-gate
pnpm verify:phase13-ci-safety-refresh-gate
pnpm verify:phase12-safety-manifest-gate
pnpm verify:phase11-age-retention-gate
pnpm verify:phase10-ci-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
pnpm --filter @clawperch/desktop typecheck
python3 -m py_compile scripts/generate_phase18_release_readiness_metadata.py scripts/verify_phase33_release_evidence_drill_script.py
pnpm verify:sensitive
git diff --check
```

Expected: all commands pass. The Phase 33 gate also runs Phase 32/31/30/29/28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.

- [ ] **Step 2: Inspect boundary diff**

Inspect the diff for Tauri command additions, source reads, Command Broker changes, scanner expansion, retention changes, raw output/payload retention, CI artifact upload, export/archive behavior, external-link behavior, local file-open behavior, review-state persistence, drill-progress persistence, or non-inert Settings actions.

- [ ] **Step 3: Commit implementation checkpoint**

```bash
git add docs/release/clawperch-v5-release-evidence-drill-script.json scripts/generate_phase18_release_readiness_metadata.py apps/desktop/src/features/settings/releaseReadiness.ts apps/desktop/src/features/settings/SettingsPanel.tsx scripts/verify_phase33_release_evidence_drill_script.py package.json README.md tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "feat: 添加 Phase 33 发布证据演练脚本"
```

Expected: commit succeeds after verification.

## Exit Criteria

- [ ] ADR 0030, Phase 33 spec, and Phase 33 plan exist and contain no placeholders.
- [ ] Red tests fail for the expected missing drill script metadata/UI/verifier reasons before implementation.
- [ ] `docs/release/clawperch-v5-release-evidence-drill-script.json` contains sanitized drill rows only.
- [ ] Generated Settings metadata and Settings UI render `发布证据演练脚本` as read-only text.
- [ ] `pnpm verify:phase33-release-evidence-drill-script-gate` passes and calls the upstream Phase 32 gate.
- [ ] Phase 33 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local-file-open behavior, review-state persistence, drill-progress persistence, or any runtime capability.
