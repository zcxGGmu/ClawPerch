# ClawPerch V5 Phase 21 Release Readiness Boundary Matrix Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a sanitized static release-readiness boundary matrix and render it in Settings without enabling runtime/source/command/scanner/retention behavior.

**Architecture:** Keep the Phase 16 safety-gate index, Phase 19 history snapshot, and Phase 20 review checklist as checked-in sources. Add a checked-in boundary matrix JSON, extend the existing offline generator with an optional boundary mode, render read-only boundary rows in Settings, and add a Phase 21 verifier that calls the upstream Phase 20 gate while preventing circular dependencies.

**Tech Stack:** JSON release metadata, Python generator/verifier and pytest, React/TypeScript Settings metadata, Vitest/React Testing Library, pnpm workspace scripts, Markdown status docs.

---

## Files

- Create: `docs/architecture/adr-0018-release-readiness-boundary-matrix.md`
- Create: `docs/superpowers/specs/2026-07-28-clawperch-v5-release-readiness-boundary-matrix-design.md`
- Create: `docs/superpowers/plans/2026-07-28-clawperch-v5-phase21-release-readiness-boundary-matrix.md`
- Create: `docs/release/clawperch-v5-release-readiness-boundary-matrix.json`
- Create: `scripts/verify_phase21_release_readiness_boundary_matrix.py`
- Create: `scripts/tests/test_phase21_release_readiness_boundary_matrix.py`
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
- Do not store raw command output, raw provider payloads, local paths, prompts, logs, scanner file contents, adapter stdout/stderr, or full shell commands.
- Keep Settings release readiness inert and read-only.

### Task 1: Planning and Red-Test Checkpoint

**Files:**
- Create: `docs/architecture/adr-0018-release-readiness-boundary-matrix.md`
- Create: `docs/superpowers/specs/2026-07-28-clawperch-v5-release-readiness-boundary-matrix-design.md`
- Create: `docs/superpowers/plans/2026-07-28-clawperch-v5-phase21-release-readiness-boundary-matrix.md`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.test.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.test.tsx`
- Create: `scripts/tests/test_phase21_release_readiness_boundary_matrix.py`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`

- [ ] **Step 1: Add the Red metadata test**

Add assertions that `releaseReadiness.boundarySchemaVersion` equals `clawperch.release-readiness-boundary-matrix.v1`, `boundaryCountLabel` equals `边界矩阵 6 项`, and `boundaryItems` use the exact ordered ids:

```typescript
[
  "fixture-determinism",
  "local-scanner-boundary",
  "command-broker-boundary",
  "raw-payload-boundary",
  "release-metadata-boundary",
  "ci-artifact-boundary",
]
```

- [ ] **Step 2: Add the Red SettingsPanel test**

Add assertions that Settings renders `发布边界矩阵`, `边界矩阵 6 项`, `Fixture mode deterministic`, `Command Broker dangerous commands blocked`, and does not render a `运行边界门禁` button.

- [ ] **Step 3: Add the Red pytest**

```python
from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VERIFIER = ROOT / "scripts" / "verify_phase21_release_readiness_boundary_matrix.py"


def test_phase21_release_readiness_boundary_matrix_runs() -> None:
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
python3 -m pytest scripts/tests/test_phase21_release_readiness_boundary_matrix.py -q
```

Expected: frontend tests fail because boundary metadata/UI are missing; pytest fails because the Phase 21 verifier does not exist.

- [ ] **Step 5: Run planning checks**

Run:

```bash
python3 - <<'PY'
from pathlib import Path
paths = [
    Path("docs/architecture/adr-0018-release-readiness-boundary-matrix.md"),
    Path("docs/superpowers/specs/2026-07-28-clawperch-v5-release-readiness-boundary-matrix-design.md"),
    Path("docs/superpowers/plans/2026-07-28-clawperch-v5-phase21-release-readiness-boundary-matrix.md"),
]
bad = []
for path in paths:
    text = path.read_text()
    for token in ["TB" + "D", "TO" + "DO", "FIX" + "ME", "fill" + " in"]:
        if token in text:
            bad.append(f"{path}: {token}")
if bad:
    raise SystemExit("\\n".join(bad))
PY
git diff --check
```

Expected: no placeholder tokens and no whitespace errors.

- [ ] **Step 6: Commit planning and Red-test checkpoint**

Run:

```bash
git add docs/architecture/adr-0018-release-readiness-boundary-matrix.md docs/superpowers/specs/2026-07-28-clawperch-v5-release-readiness-boundary-matrix-design.md docs/superpowers/plans/2026-07-28-clawperch-v5-phase21-release-readiness-boundary-matrix.md apps/desktop/src/features/settings/releaseReadiness.test.ts apps/desktop/src/features/settings/SettingsPanel.test.tsx scripts/tests/test_phase21_release_readiness_boundary_matrix.py tasks/todo.md tasks/clawperch-v5-development-checklist.md
git commit -m "docs: 规划 Phase 21 发布边界矩阵"
```

Expected: commit succeeds and intentionally leaves Phase 21 Red tests failing until implementation starts.

### Task 2: Boundary Matrix Metadata Implementation

**Files:**
- Create: `docs/release/clawperch-v5-release-readiness-boundary-matrix.json`
- Modify: `scripts/generate_phase18_release_readiness_metadata.py`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx`

- [ ] **Step 1: Add the sanitized boundary matrix JSON**

Create six ordered boundary items with ids `fixture-determinism`, `local-scanner-boundary`, `command-broker-boundary`, `raw-payload-boundary`, `release-metadata-boundary`, and `ci-artifact-boundary`. Use `pnpm verify:*` labels only.

- [ ] **Step 2: Extend the offline generator**

Add `--include-boundary`. It requires `--include-history --include-review`, reads the boundary matrix JSON, validates schema/order/blocked scopes/redaction flags, and renders boundary fields into `releaseReadiness.ts`.

- [ ] **Step 3: Render read-only Settings boundary matrix**

Add an inert `发布边界矩阵` section under the existing release-readiness panel. Render labels, allowed-state text, blocked-state text, and evidence command labels as text only.

- [ ] **Step 4: Run focused Green frontend tests**

Run:

```bash
python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary
pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel
```

Expected: both frontend tests pass.

### Task 3: Phase 21 Verifier and Documentation

**Files:**
- Create: `scripts/verify_phase21_release_readiness_boundary_matrix.py`
- Modify: `package.json`
- Modify: `README.md`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Add the root package script**

Add:

```json
"verify:phase21-release-boundary-matrix-gate": "python3 scripts/verify_phase21_release_readiness_boundary_matrix.py"
```

- [ ] **Step 2: Implement the Phase 21 verifier**

The verifier checks required files, boundary schema, item order, evidence command labels, blocked scopes, redaction flags, generated metadata sync, Settings inertness, README/status docs, Phase 20 upstream gate, no Phase 18/19/20 circular dependency, and `git diff --check`.

- [ ] **Step 3: Document Phase 21 in README**

Add a `### Phase 21 Release Readiness Boundary Matrix` section with the root gate command and blocked-scope summary.

- [ ] **Step 4: Update status docs**

Record planning/Red checkpoint, implementation scope, Red evidence, Green evidence, unchanged blocked scopes, and next-startup prompt.

- [ ] **Step 5: Run Green Phase 21 verification**

Run:

```bash
python3 -m pytest scripts/tests/test_phase21_release_readiness_boundary_matrix.py -q
pnpm verify:phase21-release-boundary-matrix-gate
```

Expected: both pass.

### Task 4: Final Verification, Review, and Handoff

**Files:**
- Modify: status docs if verification evidence needs refresh.

- [ ] **Step 1: Run final gate chain**

Run:

```bash
pnpm verify:phase21-release-boundary-matrix-gate
pnpm verify:phase20-release-readiness-review-gate
pnpm verify:phase19-release-readiness-history-gate
pnpm verify:phase18-release-readiness-sync-gate
pnpm verify:phase17-release-readiness-gate
pnpm verify:phase16-safety-index-gate
pnpm verify:phase15-safety-handoff-gate
pnpm verify:phase14-safety-chain-gate
pnpm verify:phase13-ci-safety-refresh-gate
pnpm verify:phase12-safety-manifest-gate
pnpm verify:phase11-age-retention-gate
pnpm verify:phase10-ci-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
pnpm --filter @clawperch/desktop typecheck
python3 -m py_compile scripts/verify_phase21_release_readiness_boundary_matrix.py scripts/generate_phase18_release_readiness_metadata.py
pnpm verify:sensitive
git diff --check
```

Expected: all pass.

- [ ] **Step 2: Review for scope creep**

Inspect the diff for Tauri command additions, source reads, Command Broker changes, scanner expansion, retention changes, raw output/payload retention, CI artifact upload, or non-inert Settings actions.

- [ ] **Step 3: Commit implementation checkpoint**

Run:

```bash
git add docs/release/clawperch-v5-release-readiness-boundary-matrix.json scripts/generate_phase18_release_readiness_metadata.py scripts/verify_phase21_release_readiness_boundary_matrix.py scripts/tests/test_phase21_release_readiness_boundary_matrix.py apps/desktop/src/features/settings/releaseReadiness.ts apps/desktop/src/features/settings/releaseReadiness.test.ts apps/desktop/src/features/settings/SettingsPanel.tsx apps/desktop/src/features/settings/SettingsPanel.test.tsx package.json README.md tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "feat: 添加 Phase 21 发布边界矩阵"
```

Expected: commit succeeds after the full Phase 21 verification chain passes.

## Self-Review Checklist for Implementers

- [ ] The Phase 21 matrix is static metadata only.
- [ ] Settings renders boundary items without IPC, file reads, shell execution, or gate-running buttons.
- [ ] Phase 18, Phase 19, and Phase 20 gates do not depend on Phase 21.
- [ ] No blocked scope changes from `blocked` to allowed.
- [ ] No redaction flag changes from `false` to retained.
