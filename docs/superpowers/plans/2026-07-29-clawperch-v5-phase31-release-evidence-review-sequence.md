# ClawPerch V5 Phase 31 Release Evidence Review Sequence Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a sanitized static release evidence review sequence and render it in Settings without enabling runtime/source/command/scanner/retention/export/archive/external-link/local-file-open or review-state behavior.

**Architecture:** Keep the existing release readiness JSON files as checked-in sources. Add a checked-in review sequence JSON, extend the existing offline generator with an optional evidence-review-sequence mode after the acceptance checklist, render read-only review sequence rows in Settings, and add a Phase 31 verifier that calls the upstream Phase 30 gate while preventing circular dependencies.

**Tech Stack:** JSON release metadata, Python generator/verifier and pytest, React/TypeScript Settings metadata, Vitest/React Testing Library, pnpm workspace scripts, Markdown status docs.

---

## Files

- Create: `docs/architecture/adr-0028-release-evidence-review-sequence.md`
- Create: `docs/superpowers/specs/2026-07-29-clawperch-v5-release-evidence-review-sequence-design.md`
- Create: `docs/superpowers/plans/2026-07-29-clawperch-v5-phase31-release-evidence-review-sequence.md`
- Create: `docs/release/clawperch-v5-release-evidence-review-sequence.json`
- Create: `scripts/verify_phase31_release_evidence_review_sequence.py`
- Create: `scripts/tests/test_phase31_release_evidence_review_sequence.py`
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
- Do not add Settings actions that run gates or record review progress.
- Do not store raw command output, raw provider payloads, local paths, prompts, logs, scanner file contents, adapter stdout/stderr, or full shell commands.
- Keep Settings release readiness inert and read-only.

### Task 1: Planning and Red-Test Checkpoint

**Files:**
- Create: `docs/architecture/adr-0028-release-evidence-review-sequence.md`
- Create: `docs/superpowers/specs/2026-07-29-clawperch-v5-release-evidence-review-sequence-design.md`
- Create: `docs/superpowers/plans/2026-07-29-clawperch-v5-phase31-release-evidence-review-sequence.md`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.test.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.test.tsx`
- Create: `scripts/tests/test_phase31_release_evidence_review_sequence.py`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`

- [ ] **Step 1: Add the Red metadata test**

Add assertions that `releaseReadiness.reviewSequenceSchemaVersion` equals `clawperch.release-evidence-review-sequence.v1`, `reviewSequenceCountLabel` equals `评审顺序 6 项`, and `reviewSequenceItems` use the exact ordered ids:

```typescript
[
  "runtime-evidence-review",
  "scanner-evidence-review",
  "command-evidence-review",
  "privacy-evidence-review",
  "artifact-evidence-review",
  "handoff-evidence-review",
]
```

- [ ] **Step 2: Add the Red SettingsPanel test**

Add assertions that Settings renders `发布证据评审顺序`, `评审顺序 6 项`, `Runtime evidence review`, `Privacy evidence review`, and does not render `导出评审顺序`, `运行评审顺序门禁`, or `记录评审进度` buttons.

- [ ] **Step 3: Add the Red pytest**

```python
from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VERIFIER = ROOT / "scripts" / "verify_phase31_release_evidence_review_sequence.py"


def test_phase31_release_evidence_review_sequence_runs() -> None:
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
python3 -m pytest scripts/tests/test_phase31_release_evidence_review_sequence.py -q
```

Expected: frontend tests fail because review sequence metadata/UI are missing; pytest fails because the Phase 31 verifier does not exist.

- [ ] **Step 5: Run planning checks**

Run:

```bash
python3 - <<'PY'
from pathlib import Path
paths = [
    Path("docs/architecture/adr-0028-release-evidence-review-sequence.md"),
    Path("docs/superpowers/specs/2026-07-29-clawperch-v5-release-evidence-review-sequence-design.md"),
    Path("docs/superpowers/plans/2026-07-29-clawperch-v5-phase31-release-evidence-review-sequence.md"),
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
git add docs/architecture/adr-0028-release-evidence-review-sequence.md docs/superpowers/specs/2026-07-29-clawperch-v5-release-evidence-review-sequence-design.md docs/superpowers/plans/2026-07-29-clawperch-v5-phase31-release-evidence-review-sequence.md apps/desktop/src/features/settings/releaseReadiness.test.ts apps/desktop/src/features/settings/SettingsPanel.test.tsx scripts/tests/test_phase31_release_evidence_review_sequence.py tasks/todo.md tasks/clawperch-v5-development-checklist.md
git commit -m "docs: 规划 Phase 31 发布证据评审顺序"
```

Expected: commit succeeds and intentionally leaves Phase 31 Red tests failing until implementation starts.

### Task 2: Review Sequence Metadata Implementation

**Files:**
- Create: `docs/release/clawperch-v5-release-evidence-review-sequence.json`
- Modify: `scripts/generate_phase18_release_readiness_metadata.py`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx`

- [ ] **Step 1: Add the sanitized review sequence JSON**

Create six ordered review sequence items with ids `runtime-evidence-review`, `scanner-evidence-review`, `command-evidence-review`, `privacy-evidence-review`, `artifact-evidence-review`, and `handoff-evidence-review`. Use sanitized review actions, stop conditions, acceptance checklist item ids, review order numbers, and `pnpm verify:*` labels only.

- [ ] **Step 2: Extend the offline generator**

Add `--include-evidence-review-sequence`. It requires `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist`, reads the review sequence JSON, validates schema/order/labels/acceptance checklist references/review order/gate commands/blocked scopes/redaction flags, and renders review sequence fields into `releaseReadiness.ts`.

- [ ] **Step 3: Render read-only Settings review sequence**

Add an inert `发布证据评审顺序` section under the existing release-readiness panel. Render labels, acceptance checklist item ids, review order, review actions, stop conditions, and gate command labels as text only.

- [ ] **Step 4: Run focused Green frontend tests**

Run:

```bash
python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence
pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel
```

Expected: both frontend tests pass.

### Task 3: Phase 31 Verifier and Documentation

**Files:**
- Create: `scripts/verify_phase31_release_evidence_review_sequence.py`
- Modify: `package.json`
- Modify: `README.md`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Add the root package script**

Add:

```json
"verify:phase31-release-evidence-review-sequence-gate": "python3 scripts/verify_phase31_release_evidence_review_sequence.py"
```

- [ ] **Step 2: Implement the Phase 31 verifier**

The verifier checks required files, review sequence schema, item order, numeric review order, acceptance checklist item references, gate labels, blocked scopes, redaction flags, generated metadata sync, Settings inertness, README/status docs, Phase 30 upstream gate, no Phase 18/19/20/21/22/23/24/25/26/27/28/29/30 circular dependency, Phase 30 generator independence, and `git diff --check`.

- [ ] **Step 3: Document Phase 31 in README**

Add a `### Phase 31 Release Evidence Review Sequence` section with the root gate command and blocked-scope summary.

- [ ] **Step 4: Update status docs**

Record planning/Red checkpoint, implementation scope, Red evidence, Green evidence, unchanged blocked scopes, and next-startup prompt.

- [ ] **Step 5: Run Green Phase 31 verification**

Run:

```bash
python3 -m pytest scripts/tests/test_phase31_release_evidence_review_sequence.py -q
pnpm verify:phase31-release-evidence-review-sequence-gate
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
python3 -m pytest scripts/tests/test_phase31_release_evidence_review_sequence.py -q
pnpm verify:phase31-release-evidence-review-sequence-gate
pnpm verify:phase13-ci-safety-refresh-gate
pnpm verify:phase12-safety-manifest-gate
pnpm verify:phase11-age-retention-gate
pnpm verify:phase10-ci-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
pnpm --filter @clawperch/desktop typecheck
python3 -m py_compile scripts/generate_phase18_release_readiness_metadata.py scripts/verify_phase31_release_evidence_review_sequence.py
pnpm verify:sensitive
git diff --check
```

Expected: all commands pass. The Phase 31 gate also runs Phase 30/29/28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.

- [ ] **Step 2: Review the diff for boundary drift**

Inspect the diff for Tauri command additions, source reads, Command Broker changes, scanner expansion, retention changes, raw output/payload retention, CI artifact upload, export/archive behavior, external-link behavior, local file-open behavior, review-state persistence, or non-inert Settings actions.

- [ ] **Step 3: Commit implementation checkpoint**

Run:

```bash
git add docs/release/clawperch-v5-release-evidence-review-sequence.json scripts/generate_phase18_release_readiness_metadata.py apps/desktop/src/features/settings/releaseReadiness.ts apps/desktop/src/features/settings/SettingsPanel.tsx scripts/verify_phase31_release_evidence_review_sequence.py package.json README.md tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "feat: 添加 Phase 31 发布证据评审顺序"
```

Expected: implementation checkpoint commit succeeds after all verification evidence is recorded in status docs.

## Definition of Done

- [ ] ADR 0028, Phase 31 spec, and Phase 31 plan exist and contain no placeholders.
- [ ] Red tests fail for the expected missing review sequence metadata/UI/verifier reasons before implementation.
- [ ] `docs/release/clawperch-v5-release-evidence-review-sequence.json` contains sanitized review sequence rows only.
- [ ] Generated Settings metadata and Settings UI render `发布证据评审顺序` as read-only text.
- [ ] Phase 31 gate and final verification chain pass.
- [ ] Phase 18 through Phase 30 generator/gate paths remain independent from Phase 31.
- [ ] Handoff docs are updated and committed with the implementation checkpoint.
