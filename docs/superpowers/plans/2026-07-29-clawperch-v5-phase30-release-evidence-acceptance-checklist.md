# ClawPerch V5 Phase 30 Release Evidence Acceptance Checklist Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a sanitized static release evidence acceptance checklist and render it in Settings without enabling runtime/source/command/scanner/retention/export/archive/external-link/local-file-open or review-state behavior.

**Architecture:** Keep the existing release readiness JSON files as checked-in sources. Add a checked-in acceptance checklist JSON, extend the existing offline generator with an optional acceptance-checklist mode after coverage matrix, render read-only acceptance rows in Settings, and add a Phase 30 verifier that calls the upstream Phase 29 gate while preventing circular dependencies.

**Tech Stack:** JSON release metadata, Python generator/verifier and pytest, React/TypeScript Settings metadata, Vitest/React Testing Library, pnpm workspace scripts, Markdown status docs.

---

## Files

- Create: `docs/architecture/adr-0027-release-evidence-acceptance-checklist.md`
- Create: `docs/superpowers/specs/2026-07-29-clawperch-v5-release-evidence-acceptance-checklist-design.md`
- Create: `docs/superpowers/plans/2026-07-29-clawperch-v5-phase30-release-evidence-acceptance-checklist.md`
- Create: `docs/release/clawperch-v5-release-evidence-acceptance-checklist.json`
- Create: `scripts/verify_phase30_release_evidence_acceptance_checklist.py`
- Create: `scripts/tests/test_phase30_release_evidence_acceptance_checklist.py`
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
- Do not add Settings actions that run gates or record acceptance decisions.
- Do not store raw command output, raw provider payloads, local paths, prompts, logs, scanner file contents, adapter stdout/stderr, or full shell commands.
- Keep Settings release readiness inert and read-only.

### Task 1: Planning and Red-Test Checkpoint

**Files:**
- Create: `docs/architecture/adr-0027-release-evidence-acceptance-checklist.md`
- Create: `docs/superpowers/specs/2026-07-29-clawperch-v5-release-evidence-acceptance-checklist-design.md`
- Create: `docs/superpowers/plans/2026-07-29-clawperch-v5-phase30-release-evidence-acceptance-checklist.md`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.test.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.test.tsx`
- Create: `scripts/tests/test_phase30_release_evidence_acceptance_checklist.py`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`

- [ ] **Step 1: Add the Red metadata test**

Add assertions that `releaseReadiness.acceptanceChecklistSchemaVersion` equals `clawperch.release-evidence-acceptance-checklist.v1`, `acceptanceChecklistCountLabel` equals `验收清单 6 项`, and `acceptanceChecklistItems` use the exact ordered ids:

```typescript
[
  "runtime-evidence-acceptance",
  "scanner-evidence-acceptance",
  "command-evidence-acceptance",
  "privacy-evidence-acceptance",
  "artifact-evidence-acceptance",
  "handoff-evidence-acceptance",
]
```

- [ ] **Step 2: Add the Red SettingsPanel test**

Add assertions that Settings renders `发布证据验收清单`, `验收清单 6 项`, `Runtime evidence acceptance`, `Privacy evidence acceptance`, and does not render `导出验收清单`, `运行验收门禁`, or `记录验收结果` buttons.

- [ ] **Step 3: Add the Red pytest**

```python
from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VERIFIER = ROOT / "scripts" / "verify_phase30_release_evidence_acceptance_checklist.py"


def test_phase30_release_evidence_acceptance_checklist_runs() -> None:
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
python3 -m pytest scripts/tests/test_phase30_release_evidence_acceptance_checklist.py -q
```

Expected: frontend tests fail because acceptance checklist metadata/UI are missing; pytest fails because the Phase 30 verifier does not exist.

- [ ] **Step 5: Run planning checks**

Run:

```bash
python3 - <<'PY'
from pathlib import Path
paths = [
    Path("docs/architecture/adr-0027-release-evidence-acceptance-checklist.md"),
    Path("docs/superpowers/specs/2026-07-29-clawperch-v5-release-evidence-acceptance-checklist-design.md"),
    Path("docs/superpowers/plans/2026-07-29-clawperch-v5-phase30-release-evidence-acceptance-checklist.md"),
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
git add docs/architecture/adr-0027-release-evidence-acceptance-checklist.md docs/superpowers/specs/2026-07-29-clawperch-v5-release-evidence-acceptance-checklist-design.md docs/superpowers/plans/2026-07-29-clawperch-v5-phase30-release-evidence-acceptance-checklist.md apps/desktop/src/features/settings/releaseReadiness.test.ts apps/desktop/src/features/settings/SettingsPanel.test.tsx scripts/tests/test_phase30_release_evidence_acceptance_checklist.py tasks/todo.md tasks/clawperch-v5-development-checklist.md
git commit -m "docs: 规划 Phase 30 发布证据验收清单"
```

Expected: commit succeeds and intentionally leaves Phase 30 Red tests failing until implementation starts.

### Task 2: Acceptance Checklist Metadata Implementation

**Files:**
- Create: `docs/release/clawperch-v5-release-evidence-acceptance-checklist.json`
- Modify: `scripts/generate_phase18_release_readiness_metadata.py`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx`

- [ ] **Step 1: Add the sanitized acceptance checklist JSON**

Create six ordered acceptance checklist items with ids `runtime-evidence-acceptance`, `scanner-evidence-acceptance`, `command-evidence-acceptance`, `privacy-evidence-acceptance`, `artifact-evidence-acceptance`, and `handoff-evidence-acceptance`. Use sanitized criteria, rejection triggers, coverage matrix item ids, and `pnpm verify:*` labels only.

- [ ] **Step 2: Extend the offline generator**

Add `--include-acceptance-checklist`. It requires `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix`, reads the acceptance checklist JSON, validates schema/order/labels/coverage matrix references/gate commands/blocked scopes/redaction flags, and renders acceptance checklist fields into `releaseReadiness.ts`.

- [ ] **Step 3: Render read-only Settings acceptance checklist**

Add an inert `发布证据验收清单` section under the existing release-readiness panel. Render labels, coverage matrix item ids, acceptance criteria, rejection triggers, and gate command labels as text only.

- [ ] **Step 4: Run focused Green frontend tests**

Run:

```bash
python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist
pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel
```

Expected: both frontend tests pass.

### Task 3: Phase 30 Verifier and Documentation

**Files:**
- Create: `scripts/verify_phase30_release_evidence_acceptance_checklist.py`
- Modify: `package.json`
- Modify: `README.md`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Add the root package script**

Add:

```json
"verify:phase30-release-evidence-acceptance-checklist-gate": "python3 scripts/verify_phase30_release_evidence_acceptance_checklist.py"
```

- [ ] **Step 2: Implement the Phase 30 verifier**

The verifier checks required files, acceptance checklist schema, item order, coverage matrix item references, gate labels, blocked scopes, redaction flags, generated metadata sync, Settings inertness, README/status docs, Phase 29 upstream gate, no Phase 18/19/20/21/22/23/24/25/26/27/28/29 circular dependency, Phase 29 generator independence, and `git diff --check`.

- [ ] **Step 3: Document Phase 30 in README**

Add a `### Phase 30 Release Evidence Acceptance Checklist` section with the root gate command and blocked-scope summary.

- [ ] **Step 4: Update status docs**

Record planning/Red checkpoint, implementation scope, Red evidence, Green evidence, unchanged blocked scopes, and next-startup prompt.

- [ ] **Step 5: Run Green Phase 30 verification**

Run:

```bash
python3 -m pytest scripts/tests/test_phase30_release_evidence_acceptance_checklist.py -q
pnpm verify:phase30-release-evidence-acceptance-checklist-gate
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
python3 -m pytest scripts/tests/test_phase30_release_evidence_acceptance_checklist.py -q
pnpm verify:phase30-release-evidence-acceptance-checklist-gate
pnpm verify:phase13-ci-safety-refresh-gate
pnpm verify:phase12-safety-manifest-gate
pnpm verify:phase11-age-retention-gate
pnpm verify:phase10-ci-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
pnpm --filter @clawperch/desktop typecheck
python3 -m py_compile scripts/generate_phase18_release_readiness_metadata.py scripts/verify_phase30_release_evidence_acceptance_checklist.py
pnpm verify:sensitive
git diff --check
```

Expected: all commands pass. The Phase 30 gate also runs Phase 29/28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.

- [ ] **Step 2: Review the diff for boundary drift**

Inspect the diff for Tauri command additions, source reads, Command Broker changes, scanner expansion, retention changes, raw output/payload retention, CI artifact upload, export/archive behavior, external-link behavior, local file-open behavior, review-state persistence, or non-inert Settings actions.

- [ ] **Step 3: Commit implementation checkpoint**

Run:

```bash
git add docs/release/clawperch-v5-release-evidence-acceptance-checklist.json scripts/generate_phase18_release_readiness_metadata.py apps/desktop/src/features/settings/releaseReadiness.ts apps/desktop/src/features/settings/SettingsPanel.tsx scripts/verify_phase30_release_evidence_acceptance_checklist.py package.json README.md tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "feat: 添加 Phase 30 发布证据验收清单"
```

Expected: implementation checkpoint commit succeeds after all verification evidence is recorded in status docs.

## Definition of Done

- [ ] ADR 0027, Phase 30 spec, and Phase 30 plan exist and contain no placeholders.
- [ ] Red tests fail for the expected missing acceptance checklist metadata/UI/verifier reasons before implementation.
- [ ] `docs/release/clawperch-v5-release-evidence-acceptance-checklist.json` contains sanitized acceptance rows only.
- [ ] Generated Settings metadata and Settings UI render `发布证据验收清单` as read-only text.
- [ ] Phase 30 gate and final verification chain pass.
- [ ] Phase 18 through Phase 29 generator/gate paths remain independent from Phase 30.
- [ ] Handoff docs are updated and committed with the implementation checkpoint.
