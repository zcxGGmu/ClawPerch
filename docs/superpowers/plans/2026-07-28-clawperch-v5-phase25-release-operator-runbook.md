# ClawPerch V5 Phase 25 Release Operator Runbook Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a sanitized static release operator runbook and render it in Settings without enabling runtime/source/command/scanner/retention/export/archive behavior.

**Architecture:** Keep the existing safety-gate index, history, review checklist, boundary matrix, handoff packet, risk register, decision summary, release notes, and QA checklist as checked-in sources. Add a checked-in operator runbook JSON, extend the existing offline generator with an optional runbook mode after decision, render read-only runbook rows in Settings, and add a Phase 25 verifier that calls the upstream Phase 24 gate while preventing circular dependencies.

**Tech Stack:** JSON release metadata, Python generator/verifier and pytest, React/TypeScript Settings metadata, Vitest/React Testing Library, pnpm workspace scripts, Markdown status docs.

---

## Files

- Create: `docs/architecture/adr-0022-release-operator-runbook.md`
- Create: `docs/superpowers/specs/2026-07-28-clawperch-v5-release-operator-runbook-design.md`
- Create: `docs/superpowers/plans/2026-07-28-clawperch-v5-phase25-release-operator-runbook.md`
- Create: `docs/release/clawperch-v5-release-operator-runbook.json`
- Create: `scripts/verify_phase25_release_operator_runbook.py`
- Create: `scripts/tests/test_phase25_release_operator_runbook.py`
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
- Do not add SQLite tables or retention behavior.
- Do not add Command Broker actions.
- Do not upload CI artifacts.
- Do not export files, create archives, or add download behavior.
- Do not store raw command output, raw provider payloads, local paths, prompts, logs, scanner file contents, adapter stdout/stderr, or full shell commands.
- Keep Settings release readiness inert and read-only.

### Task 1: Planning and Red-Test Checkpoint

**Files:**
- Create: `docs/architecture/adr-0022-release-operator-runbook.md`
- Create: `docs/superpowers/specs/2026-07-28-clawperch-v5-release-operator-runbook-design.md`
- Create: `docs/superpowers/plans/2026-07-28-clawperch-v5-phase25-release-operator-runbook.md`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.test.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.test.tsx`
- Create: `scripts/tests/test_phase25_release_operator_runbook.py`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`

- [ ] **Step 1: Add the Red metadata test**

Add assertions that `releaseReadiness.runbookSchemaVersion` equals `clawperch.release-operator-runbook.v1`, `runbookCountLabel` equals `操作手册 6 项`, and `runbookItems` use the exact ordered ids:

```typescript
[
  "confirm-startup-state",
  "review-decision-summary",
  "review-risk-register",
  "review-handoff-packet",
  "run-release-candidate-gate",
  "confirm-sensitive-boundary",
]
```

- [ ] **Step 2: Add the Red SettingsPanel test**

Add assertions that Settings renders `发布操作手册`, `操作手册 6 项`, `Confirm startup state`, `Confirm sensitive boundary`, and does not render `导出操作手册` or `运行操作手册门禁` buttons.

- [ ] **Step 3: Add the Red pytest**

```python
from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VERIFIER = ROOT / "scripts" / "verify_phase25_release_operator_runbook.py"


def test_phase25_release_operator_runbook_runs() -> None:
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
python3 -m pytest scripts/tests/test_phase25_release_operator_runbook.py -q
```

Expected: frontend tests fail because runbook metadata/UI are missing; pytest fails because the Phase 25 verifier does not exist.

- [ ] **Step 5: Run planning checks**

Run:

```bash
python3 - <<'PY'
from pathlib import Path
paths = [
    Path("docs/architecture/adr-0022-release-operator-runbook.md"),
    Path("docs/superpowers/specs/2026-07-28-clawperch-v5-release-operator-runbook-design.md"),
    Path("docs/superpowers/plans/2026-07-28-clawperch-v5-phase25-release-operator-runbook.md"),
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
git add docs/architecture/adr-0022-release-operator-runbook.md docs/superpowers/specs/2026-07-28-clawperch-v5-release-operator-runbook-design.md docs/superpowers/plans/2026-07-28-clawperch-v5-phase25-release-operator-runbook.md apps/desktop/src/features/settings/releaseReadiness.test.ts apps/desktop/src/features/settings/SettingsPanel.test.tsx scripts/tests/test_phase25_release_operator_runbook.py tasks/todo.md tasks/clawperch-v5-development-checklist.md
git commit -m "docs: 规划 Phase 25 发布操作手册"
```

Expected: commit succeeds and intentionally leaves Phase 25 Red tests failing until implementation starts.

### Task 2: Operator Runbook Metadata Implementation

**Files:**
- Create: `docs/release/clawperch-v5-release-operator-runbook.json`
- Modify: `scripts/generate_phase18_release_readiness_metadata.py`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx`

- [ ] **Step 1: Add the sanitized operator runbook JSON**

Create six ordered runbook items with ids `confirm-startup-state`, `review-decision-summary`, `review-risk-register`, `review-handoff-packet`, `run-release-candidate-gate`, and `confirm-sensitive-boundary`. Use sanitized text and `pnpm verify:*` labels only.

- [ ] **Step 2: Extend the offline generator**

Add `--include-runbook`. It requires `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision`, reads the operator runbook JSON, validates schema/order/actions/results/evidence commands/blocked scopes/redaction flags, and renders runbook fields into `releaseReadiness.ts`.

- [ ] **Step 3: Render read-only Settings runbook**

Add an inert `发布操作手册` section under the existing release-readiness panel. Render labels, operator action text, expected result text, and evidence command labels as text only.

- [ ] **Step 4: Run focused Green frontend tests**

Run:

```bash
python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook
pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel
```

Expected: both frontend tests pass.

### Task 3: Phase 25 Verifier and Documentation

**Files:**
- Create: `scripts/verify_phase25_release_operator_runbook.py`
- Modify: `package.json`
- Modify: `README.md`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Add the root package script**

Add:

```json
"verify:phase25-release-operator-runbook-gate": "python3 scripts/verify_phase25_release_operator_runbook.py"
```

- [ ] **Step 2: Implement the Phase 25 verifier**

The verifier checks required files, runbook schema, item order, action/result text, evidence command labels, blocked scopes, redaction flags, generated metadata sync, Settings inertness, README/status docs, Phase 24 upstream gate, no Phase 18/19/20/21/22/23/24 circular dependency, Phase 24 generator independence, and `git diff --check`.

- [ ] **Step 3: Document Phase 25 in README**

Add a `### Phase 25 Release Operator Runbook` section with the root gate command and blocked-scope summary.

- [ ] **Step 4: Update status docs**

Record planning/Red checkpoint, implementation scope, Red evidence, Green evidence, unchanged blocked scopes, and next-startup prompt.

- [ ] **Step 5: Run Green Phase 25 verification**

Run:

```bash
python3 -m pytest scripts/tests/test_phase25_release_operator_runbook.py -q
pnpm verify:phase25-release-operator-runbook-gate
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
python3 -m pytest scripts/tests/test_phase25_release_operator_runbook.py -q
pnpm verify:phase25-release-operator-runbook-gate
pnpm verify:phase13-ci-safety-refresh-gate
pnpm verify:phase12-safety-manifest-gate
pnpm verify:phase11-age-retention-gate
pnpm verify:phase10-ci-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
pnpm --filter @clawperch/desktop typecheck
python3 -m py_compile scripts/generate_phase18_release_readiness_metadata.py scripts/verify_phase25_release_operator_runbook.py
pnpm verify:sensitive
git diff --check
```

Expected: all commands pass. The Phase 25 gate also runs Phase 24/23/22/21/20/19/18/17/16/15/14 upstream gates.

- [ ] **Step 2: Review the diff for boundary drift**

Inspect the diff for Tauri command additions, source reads, Command Broker changes, scanner expansion, retention changes, raw output/payload retention, CI artifact upload, export/archive behavior, or non-inert Settings actions.

- [ ] **Step 3: Commit implementation checkpoint**

Run:

```bash
git add docs/release/clawperch-v5-release-operator-runbook.json scripts/generate_phase18_release_readiness_metadata.py apps/desktop/src/features/settings/releaseReadiness.ts apps/desktop/src/features/settings/SettingsPanel.tsx scripts/verify_phase25_release_operator_runbook.py package.json README.md tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "feat: 添加 Phase 25 发布操作手册"
```

Expected: commit succeeds after the full Phase 25 verification chain passes.

## Self-Review Checklist for Implementers

- [ ] ADR/spec/plan name Phase 25 consistently and contain no placeholder tokens.
- [ ] Red tests fail for missing generated runbook fields, missing Settings UI, and missing verifier.
- [ ] Runbook JSON stores sanitized operator metadata only.
- [ ] Generator requires decision metadata before runbook metadata and keeps earlier include modes independent.
- [ ] Settings renders text only and adds no buttons, IPC, file reads, shell execution, export, archive, upload, or gate-running behavior.
- [ ] Phase 25 verifier calls the upstream Phase 24 gate and proves Phase 18-24 gates do not depend on Phase 25.
- [ ] Final verification includes focused tests, Phase 25 gate, explicit upstream gates, desktop typecheck, Python compile, sensitive scan, and `git diff --check`.
