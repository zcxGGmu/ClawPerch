# ClawPerch V5 Phase 20 Release Readiness Review Checklist Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a sanitized static release-readiness review checklist and render it in Settings without enabling runtime/source/command/scanner/retention behavior.

**Architecture:** Keep the Phase 16 safety-gate index and Phase 19 history snapshot as checked-in sources. Add a checked-in review JSON, extend the existing offline generator with an optional review mode, render read-only checklist rows in Settings, and add a Phase 20 verifier that calls the upstream Phase 19 gate while preventing circular dependencies.

**Tech Stack:** JSON release metadata, Python generator/verifier and pytest, React/TypeScript Settings metadata, Vitest/React Testing Library, pnpm workspace scripts, Markdown status docs.

---

## Files

- Create: `docs/architecture/adr-0017-release-readiness-review-checklist.md`
- Create: `docs/superpowers/specs/2026-07-27-clawperch-v5-release-readiness-review-checklist-design.md`
- Create: `docs/superpowers/plans/2026-07-27-clawperch-v5-phase20-release-readiness-review-checklist.md`
- Create: `docs/release/clawperch-v5-release-readiness-review.json`
- Create: `scripts/verify_phase20_release_readiness_review_checklist.py`
- Create: `scripts/tests/test_phase20_release_readiness_review_checklist.py`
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
- Create: `docs/architecture/adr-0017-release-readiness-review-checklist.md`
- Create: `docs/superpowers/specs/2026-07-27-clawperch-v5-release-readiness-review-checklist-design.md`
- Create: `docs/superpowers/plans/2026-07-27-clawperch-v5-phase20-release-readiness-review-checklist.md`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.test.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.test.tsx`
- Create: `scripts/tests/test_phase20_release_readiness_review_checklist.py`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`

- [ ] **Step 1: Add the Red metadata test**

Add assertions that `releaseReadiness.reviewSchemaVersion` equals `clawperch.release-readiness-review.v1`, `reviewCountLabel` equals `发布核对 5 项`, and `reviewItems` use the exact ordered ids:

```typescript
[
  "current-gate-chain",
  "metadata-sync",
  "history-snapshot",
  "blocked-scope-review",
  "handoff-freshness",
]
```

- [ ] **Step 2: Add the Red SettingsPanel test**

Add assertions that Settings renders `发布核对清单`, `发布核对 5 项`, `确认当前安全门禁链仍然同步`, `确认状态交接和启动提示保持最新`, and does not render a `运行核对门禁` button.

- [ ] **Step 3: Add the Red pytest**

```python
from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VERIFIER = ROOT / "scripts" / "verify_phase20_release_readiness_review_checklist.py"


def test_phase20_release_readiness_review_checklist_runs() -> None:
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
python3 -m pytest scripts/tests/test_phase20_release_readiness_review_checklist.py -q
```

Expected: frontend tests fail because review metadata/UI are missing; pytest fails because the Phase 20 verifier does not exist.

- [ ] **Step 5: Run planning checks**

Run:

```bash
python3 - <<'PY'
from pathlib import Path
paths = [
    Path("docs/architecture/adr-0017-release-readiness-review-checklist.md"),
    Path("docs/superpowers/specs/2026-07-27-clawperch-v5-release-readiness-review-checklist-design.md"),
    Path("docs/superpowers/plans/2026-07-27-clawperch-v5-phase20-release-readiness-review-checklist.md"),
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
git add docs/architecture/adr-0017-release-readiness-review-checklist.md docs/superpowers/specs/2026-07-27-clawperch-v5-release-readiness-review-checklist-design.md docs/superpowers/plans/2026-07-27-clawperch-v5-phase20-release-readiness-review-checklist.md apps/desktop/src/features/settings/releaseReadiness.test.ts apps/desktop/src/features/settings/SettingsPanel.test.tsx scripts/tests/test_phase20_release_readiness_review_checklist.py tasks/todo.md tasks/clawperch-v5-development-checklist.md
git commit -m "docs: 规划 Phase 20 发布就绪核对清单"
```

Expected: commit succeeds and intentionally leaves Phase 20 Red tests failing until implementation starts.

### Task 2: Review Metadata Implementation

**Files:**
- Create: `docs/release/clawperch-v5-release-readiness-review.json`
- Modify: `scripts/generate_phase18_release_readiness_metadata.py`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx`

- [ ] **Step 1: Add the sanitized review JSON**

Create five ordered review items with ids `current-gate-chain`, `metadata-sync`, `history-snapshot`, `blocked-scope-review`, and `handoff-freshness`. Use `pnpm verify:*` labels only.

- [ ] **Step 2: Extend the offline generator**

Add `--include-review`. It requires `--include-history`, reads the review JSON, validates schema/order/blocked scopes/redaction flags, and renders review fields into `releaseReadiness.ts`.

- [ ] **Step 3: Render read-only Settings review checklist**

Add an inert `发布核对清单` section under the existing release-readiness panel. Render labels, categories, evidence command labels, and required status as text only.

- [ ] **Step 4: Run focused Green frontend tests**

Run:

```bash
python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review
pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel
```

Expected: both frontend tests pass.

### Task 3: Phase 20 Verifier and Documentation

**Files:**
- Create: `scripts/verify_phase20_release_readiness_review_checklist.py`
- Modify: `package.json`
- Modify: `README.md`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Add the root package script**

Add:

```json
"verify:phase20-release-readiness-review-gate": "python3 scripts/verify_phase20_release_readiness_review_checklist.py"
```

- [ ] **Step 2: Implement the Phase 20 verifier**

The verifier checks required files, review schema, item order, evidence command labels, blocked scopes, redaction flags, generated metadata sync, Settings inertness, README/status docs, Phase 19 upstream gate, no Phase 18/19 circular dependency, and `git diff --check`.

- [ ] **Step 3: Document Phase 20 in README**

Add a `### Phase 20 Release Readiness Review Checklist` section with the root gate command and blocked-scope summary.

- [ ] **Step 4: Update status docs**

Record planning/Red checkpoint, implementation scope, Red evidence, Green evidence, unchanged blocked scopes, and next-startup prompt.

- [ ] **Step 5: Run Green Phase 20 verification**

Run:

```bash
python3 -m pytest scripts/tests/test_phase20_release_readiness_review_checklist.py -q
pnpm verify:phase20-release-readiness-review-gate
```

Expected: both pass.

### Task 4: Final Verification, Review, and Handoff

**Files:**
- Modify: status docs if verification evidence needs refresh.

- [ ] **Step 1: Run final gate chain**

Run:

```bash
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
python3 -m py_compile scripts/verify_phase20_release_readiness_review_checklist.py scripts/generate_phase18_release_readiness_metadata.py
pnpm verify:sensitive
git diff --check
```

Expected: all pass.

- [ ] **Step 2: Review for scope creep**

Inspect the diff for Tauri command additions, source reads, Command Broker changes, scanner expansion, retention changes, raw output/payload retention, CI artifact upload, or non-inert Settings actions.

- [ ] **Step 3: Commit implementation checkpoint**

Run:

```bash
git add docs/release/clawperch-v5-release-readiness-review.json scripts/generate_phase18_release_readiness_metadata.py scripts/verify_phase20_release_readiness_review_checklist.py scripts/tests/test_phase20_release_readiness_review_checklist.py apps/desktop/src/features/settings/releaseReadiness.ts apps/desktop/src/features/settings/releaseReadiness.test.ts apps/desktop/src/features/settings/SettingsPanel.tsx apps/desktop/src/features/settings/SettingsPanel.test.tsx package.json README.md tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "feat: 添加 Phase 20 发布就绪核对清单"
```

Expected: commit succeeds.

- [ ] **Step 4: Commit final status handoff**

If implementation and status are split, refresh status docs again and commit:

```bash
git add tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "docs: 记录 Phase 20 发布就绪核对清单状态"
```

Expected: final status commit succeeds and `git log -1 --oneline` returns the newest status checkpoint.

## Self-Review Checklist for Implementers

- [ ] Phase 20 starts from Red frontend tests and Red pytest before implementation.
- [ ] Review checklist contains sanitized metadata only.
- [ ] Settings renders checklist as read-only text with no gate-running action.
- [ ] Phase 20 verifier calls Phase 19 but Phase 18 and Phase 19 do not require Phase 20.
- [ ] No logs ingestion, `local-guarded` mutation, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, or runtime capability is enabled.
