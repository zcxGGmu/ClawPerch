# ClawPerch V5 Phase 32 Release Evidence Escalation Matrix Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a sanitized static release evidence escalation matrix and render it in Settings without enabling runtime/source/command/scanner/retention/export/archive/external-link/local-file-open or review-state behavior.

**Architecture:** Keep the existing release readiness JSON files as checked-in sources. Add a checked-in escalation matrix JSON, extend the existing offline generator with an optional evidence-escalation-matrix mode after the review sequence, render read-only escalation rows in Settings, and add a Phase 32 verifier that calls the upstream Phase 31 gate while preventing circular dependencies.

**Tech Stack:** JSON release metadata, Python generator/verifier and pytest, React/TypeScript Settings metadata, Vitest/React Testing Library, pnpm workspace scripts, Markdown status docs.

---

## Files

- Create: `docs/architecture/adr-0029-release-evidence-escalation-matrix.md`
- Create: `docs/superpowers/specs/2026-07-30-clawperch-v5-release-evidence-escalation-matrix-design.md`
- Create: `docs/superpowers/plans/2026-07-30-clawperch-v5-phase32-release-evidence-escalation-matrix.md`
- Create: `docs/release/clawperch-v5-release-evidence-escalation-matrix.json`
- Create: `scripts/verify_phase32_release_evidence_escalation_matrix.py`
- Create: `scripts/tests/test_phase32_release_evidence_escalation_matrix.py`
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

## Scope Guardrails

- Do not add or modify Tauri commands.
- Do not read real provider sources.
- Do not add SQLite tables, review-state storage, or retention behavior.
- Do not add Command Broker actions.
- Do not upload CI artifacts.
- Do not export files, create archives, open external links, or open local files.
- Do not add Settings actions that run gates, create tickets, or record escalation progress.
- Do not store raw command output, raw provider payloads, local paths, prompts, logs, scanner file contents, adapter stdout/stderr, or full shell commands.
- Keep Settings release readiness inert and read-only.

### Task 1: Planning and Red-Test Checkpoint

**Files:**
- Create: `docs/architecture/adr-0029-release-evidence-escalation-matrix.md`
- Create: `docs/superpowers/specs/2026-07-30-clawperch-v5-release-evidence-escalation-matrix-design.md`
- Create: `docs/superpowers/plans/2026-07-30-clawperch-v5-phase32-release-evidence-escalation-matrix.md`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.test.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.test.tsx`
- Create: `scripts/tests/test_phase32_release_evidence_escalation_matrix.py`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`

- [ ] **Step 1: Add the Red metadata test**

Add assertions that `releaseReadiness.escalationMatrixSchemaVersion` equals `clawperch.release-evidence-escalation-matrix.v1`, `escalationMatrixCountLabel` equals `升级矩阵 6 项`, and `escalationMatrixItems` use the exact ordered ids:

```typescript
[
  "runtime-evidence-escalation",
  "scanner-evidence-escalation",
  "command-evidence-escalation",
  "privacy-evidence-escalation",
  "artifact-evidence-escalation",
  "handoff-evidence-escalation",
]
```

- [ ] **Step 2: Add the Red SettingsPanel test**

Add assertions that Settings renders `发布证据升级矩阵`, `升级矩阵 6 项`, `Runtime evidence escalation`, `Privacy evidence escalation`, and does not render `导出升级矩阵`, `运行升级矩阵门禁`, or `记录升级状态` buttons.

- [ ] **Step 3: Add the Red pytest**

```python
from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VERIFIER = ROOT / "scripts" / "verify_phase32_release_evidence_escalation_matrix.py"


def test_phase32_release_evidence_escalation_matrix_runs() -> None:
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

- [ ] **Step 4: Run the Red tests**

Run:

```bash
pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel
python3 -m pytest scripts/tests/test_phase32_release_evidence_escalation_matrix.py -q
```

Expected: frontend tests fail because escalation matrix metadata/UI are missing; pytest fails because the Phase 32 verifier does not exist.

- [ ] **Step 5: Run planning checks**

Run:

```bash
python3 - <<'PY'
from pathlib import Path
paths = [
    Path("docs/architecture/adr-0029-release-evidence-escalation-matrix.md"),
    Path("docs/superpowers/specs/2026-07-30-clawperch-v5-release-evidence-escalation-matrix-design.md"),
    Path("docs/superpowers/plans/2026-07-30-clawperch-v5-phase32-release-evidence-escalation-matrix.md"),
]
bad = []
for path in paths:
    text = path.read_text()
    for token in ["TB" + "D", "TO" + "DO", "FIX" + "ME", "fill" + " in"]:
        if token in text:
            bad.append(f"{path}: {token}")
if bad:
    raise SystemExit("\n".join(bad))
PY
git diff --check
```

Expected: no placeholder tokens and no whitespace errors.

- [ ] **Step 6: Commit planning and Red-test checkpoint**

Run:

```bash
git add docs/architecture/adr-0029-release-evidence-escalation-matrix.md docs/superpowers/specs/2026-07-30-clawperch-v5-release-evidence-escalation-matrix-design.md docs/superpowers/plans/2026-07-30-clawperch-v5-phase32-release-evidence-escalation-matrix.md apps/desktop/src/features/settings/releaseReadiness.test.ts apps/desktop/src/features/settings/SettingsPanel.test.tsx scripts/tests/test_phase32_release_evidence_escalation_matrix.py tasks/todo.md tasks/clawperch-v5-development-checklist.md
git commit -m "docs: 规划 Phase 32 发布证据升级矩阵"
```

Expected: commit succeeds and intentionally leaves Phase 32 Red tests failing until implementation starts.

### Task 2: Escalation Matrix Metadata Implementation

**Files:**
- Create: `docs/release/clawperch-v5-release-evidence-escalation-matrix.json`
- Modify: `scripts/generate_phase18_release_readiness_metadata.py`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx`

- [ ] **Step 1: Add the sanitized escalation matrix JSON**

Create six ordered escalation matrix items with ids `runtime-evidence-escalation`, `scanner-evidence-escalation`, `command-evidence-escalation`, `privacy-evidence-escalation`, `artifact-evidence-escalation`, and `handoff-evidence-escalation`. Use sanitized escalation triggers, safe responses, review sequence item ids, escalation order numbers, and `pnpm verify:*` labels only.

- [ ] **Step 2: Extend the offline generator**

Add `--include-evidence-escalation-matrix`. It requires `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence`, reads the escalation matrix JSON, validates schema/order/labels/review sequence references/escalation order/gate commands/blocked scopes/redaction flags, and renders escalation matrix fields into `releaseReadiness.ts`.

- [ ] **Step 3: Render read-only Settings escalation matrix**

Add an inert `发布证据升级矩阵` section under the existing release-readiness panel. Render labels, review sequence item ids, escalation order, escalation triggers, safe responses, and gate command labels as text only.

- [ ] **Step 4: Run focused Green frontend tests**

Run:

```bash
python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix
pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel
```

Expected: both frontend tests pass.

### Task 3: Phase 32 Verifier and Documentation

**Files:**
- Create: `scripts/verify_phase32_release_evidence_escalation_matrix.py`
- Modify: `package.json`
- Modify: `README.md`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Add the root package script**

Add:

```json
"verify:phase32-release-evidence-escalation-matrix-gate": "python3 scripts/verify_phase32_release_evidence_escalation_matrix.py"
```

- [ ] **Step 2: Implement the Phase 32 verifier**

The verifier checks required files, escalation matrix schema, item order, numeric escalation order, review sequence item references, gate labels, blocked scopes, redaction flags, generated metadata sync, Settings inertness, README/status docs, Phase 31 upstream gate, no Phase 18/19/20/21/22/23/24/25/26/27/28/29/30/31 circular dependency, Phase 31 generator independence, and `git diff --check`.

- [ ] **Step 3: Document Phase 32 in README**

Add a `### Phase 32 Release Evidence Escalation Matrix` section with the root gate command and blocked-scope summary.

- [ ] **Step 4: Update status docs**

Record planning/Red checkpoint, implementation scope, Red evidence, Green evidence, unchanged blocked scopes, and next-startup prompt.

- [ ] **Step 5: Run Green Phase 32 verification**

Run:

```bash
python3 -m pytest scripts/tests/test_phase32_release_evidence_escalation_matrix.py -q
pnpm verify:phase32-release-evidence-escalation-matrix-gate
```

Expected: both pass.

### Task 4: Final Verification, Review, and Handoff

**Files:**
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Run final verification chain**

Run:

```bash
python3 -m pytest scripts/tests/test_phase32_release_evidence_escalation_matrix.py -q
pnpm verify:phase32-release-evidence-escalation-matrix-gate
pnpm verify:phase13-ci-safety-refresh-gate
pnpm verify:phase12-safety-manifest-gate
pnpm verify:phase11-age-retention-gate
pnpm verify:phase10-ci-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
pnpm --filter @clawperch/desktop typecheck
python3 -m py_compile scripts/generate_phase18_release_readiness_metadata.py scripts/verify_phase32_release_evidence_escalation_matrix.py
pnpm verify:sensitive
git diff --check
```

Expected: all commands pass. The Phase 32 gate also runs Phase 31/30/29/28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.

- [ ] **Step 2: Review the diff for boundary drift**

Inspect the diff for Tauri command additions, source reads, Command Broker changes, scanner expansion, retention changes, raw output/payload retention, CI artifact upload, export/archive behavior, external-link behavior, local file-open behavior, review-state persistence, or non-inert Settings actions.

- [ ] **Step 3: Commit implementation checkpoint**

Run:

```bash
git add docs/release/clawperch-v5-release-evidence-escalation-matrix.json scripts/generate_phase18_release_readiness_metadata.py apps/desktop/src/features/settings/releaseReadiness.ts apps/desktop/src/features/settings/SettingsPanel.tsx scripts/verify_phase32_release_evidence_escalation_matrix.py package.json README.md tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "feat: 添加 Phase 32 发布证据升级矩阵"
```

Expected: commit succeeds after verification passes and records the implementation checkpoint.
