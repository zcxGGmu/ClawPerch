# ClawPerch V5 Phase 19 Release Readiness History Snapshot Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a sanitized static release-readiness history snapshot and render it in Settings without enabling runtime/source/command/scanner/retention behavior.

**Architecture:** Keep the Phase 16 safety-gate index and Phase 18 generated Settings metadata as the source of truth. Add a checked-in history JSON, extend the existing offline generator, render read-only history rows in Settings, and add a Phase 19 verifier that calls the upstream Phase 18 gate while preventing circular dependencies.

**Tech Stack:** JSON release metadata, Python generator/verifier and pytest, React/TypeScript Settings metadata, Vitest/React Testing Library, pnpm workspace scripts, Markdown status docs.

---

## Files

- Create: `docs/architecture/adr-0016-release-readiness-history-snapshot.md`
- Create: `docs/superpowers/specs/2026-07-27-clawperch-v5-release-readiness-history-snapshot-design.md`
- Create: `docs/superpowers/plans/2026-07-27-clawperch-v5-phase19-release-readiness-history-snapshot.md`
- Create: `docs/release/clawperch-v5-release-readiness-history.json`
- Create: `scripts/verify_phase19_release_readiness_history_snapshot.py`
- Create: `scripts/tests/test_phase19_release_readiness_history_snapshot.py`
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
- Do not store raw command output, raw provider payloads, local paths, prompts, logs, scanner file contents, or adapter stdout/stderr.
- Keep Settings release readiness inert and read-only.

### Task 1: Planning and Red-Test Checkpoint

**Files:**
- Create: `docs/architecture/adr-0016-release-readiness-history-snapshot.md`
- Create: `docs/superpowers/specs/2026-07-27-clawperch-v5-release-readiness-history-snapshot-design.md`
- Create: `docs/superpowers/plans/2026-07-27-clawperch-v5-phase19-release-readiness-history-snapshot.md`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.test.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.test.tsx`
- Create: `scripts/tests/test_phase19_release_readiness_history_snapshot.py`

- [ ] **Step 1: Add the Red metadata test**

Add assertions that `releaseReadiness.historySchemaVersion` equals `clawperch.release-readiness-history.v1`, `historyCountLabel` equals `发布历史 11 项`, and `historyEntries` include Phase 18 first and Phase 8 last.

- [ ] **Step 2: Add the Red SettingsPanel test**

Add assertions that Settings renders `发布历史`, Phase 18 and Phase 8 history rows, and does not render a `运行历史门禁` button.

- [ ] **Step 3: Add the Red pytest**

```python
from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VERIFIER = ROOT / "scripts" / "verify_phase19_release_readiness_history_snapshot.py"


def test_phase19_release_readiness_history_snapshot_runs() -> None:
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
python3 -m pytest scripts/tests/test_phase19_release_readiness_history_snapshot.py -q
```

Expected: frontend tests fail because history metadata/UI are missing; pytest fails because the Phase 19 verifier does not exist.

- [ ] **Step 5: Run planning checks**

Run:

```bash
python3 - <<'PY'
from pathlib import Path
paths = [
    Path("docs/architecture/adr-0016-release-readiness-history-snapshot.md"),
    Path("docs/superpowers/specs/2026-07-27-clawperch-v5-release-readiness-history-snapshot-design.md"),
    Path("docs/superpowers/plans/2026-07-27-clawperch-v5-phase19-release-readiness-history-snapshot.md"),
]
bad = []
for path in paths:
    text = path.read_text()
    for token in ["TB" + "D", "TO" + "DO", "FIX" + "ME", "lat" + "er", "fill" + " in"]:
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
git add docs/architecture/adr-0016-release-readiness-history-snapshot.md docs/superpowers/specs/2026-07-27-clawperch-v5-release-readiness-history-snapshot-design.md docs/superpowers/plans/2026-07-27-clawperch-v5-phase19-release-readiness-history-snapshot.md apps/desktop/src/features/settings/releaseReadiness.test.ts apps/desktop/src/features/settings/SettingsPanel.test.tsx scripts/tests/test_phase19_release_readiness_history_snapshot.py
git commit -m "docs: 规划 Phase 19 发布就绪历史快照"
```

Expected: commit succeeds and intentionally leaves Phase 19 Red tests failing until implementation starts.

### Task 2: History Metadata Implementation

**Files:**
- Create: `docs/release/clawperch-v5-release-readiness-history.json`
- Modify: `scripts/generate_phase18_release_readiness_metadata.py`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx`

- [ ] **Step 1: Add the sanitized history JSON**

Create entries for Phase 18 through Phase 8, newest first. Use checkpoint labels from `tasks/next-startup-prompt.md` and existing `pnpm verify:*` gate commands only.

- [ ] **Step 2: Extend the offline generator**

Read the history JSON, validate schema/order/blocked scopes/redaction flags, and render history fields into `releaseReadiness.ts`.

- [ ] **Step 3: Render read-only Settings history**

Add an inert `发布历史` section under the existing release-readiness panel. Render labels, categories, checkpoint labels, and gate commands as text only.

- [ ] **Step 4: Run focused Green frontend tests**

Run:

```bash
python3 scripts/generate_phase18_release_readiness_metadata.py
pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel
```

Expected: both frontend tests pass.

### Task 3: Phase 19 Verifier and Documentation

**Files:**
- Create: `scripts/verify_phase19_release_readiness_history_snapshot.py`
- Modify: `package.json`
- Modify: `README.md`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Add the root package script**

Add:

```json
"verify:phase19-release-readiness-history-gate": "python3 scripts/verify_phase19_release_readiness_history_snapshot.py"
```

- [ ] **Step 2: Implement the Phase 19 verifier**

The verifier checks required files, history schema, entry order, gate commands, blocked scopes, redaction flags, generated metadata sync, Settings inertness, README/status docs, Phase 18 upstream gate, no Phase 18 circular dependency, and `git diff --check`.

- [ ] **Step 3: Document Phase 19 in README**

Add a `### Phase 19 Release Readiness History Snapshot` section with the root gate command and blocked-scope summary.

- [ ] **Step 4: Update status docs**

Record planning/Red checkpoint, implementation scope, Red evidence, Green evidence, unchanged blocked scopes, and next-startup prompt.

- [ ] **Step 5: Run Green Phase 19 verification**

Run:

```bash
python3 -m pytest scripts/tests/test_phase19_release_readiness_history_snapshot.py -q
pnpm verify:phase19-release-readiness-history-gate
```

Expected: both pass.

### Task 4: Final Verification, Review, and Handoff

**Files:**
- Modify: status docs if verification evidence needs refresh.

- [ ] **Step 1: Run final gate chain**

Run:

```bash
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
python3 -m py_compile scripts/verify_phase19_release_readiness_history_snapshot.py scripts/generate_phase18_release_readiness_metadata.py
git diff --check
```

Expected: all pass.

- [ ] **Step 2: Review for scope creep**

Inspect the diff for Tauri command additions, source reads, Command Broker changes, scanner expansion, retention changes, raw output/payload retention, CI artifact upload, or non-inert Settings actions.

- [ ] **Step 3: Commit implementation checkpoint**

Run:

```bash
git add docs/release/clawperch-v5-release-readiness-history.json scripts/generate_phase18_release_readiness_metadata.py scripts/verify_phase19_release_readiness_history_snapshot.py scripts/tests/test_phase19_release_readiness_history_snapshot.py apps/desktop/src/features/settings/releaseReadiness.ts apps/desktop/src/features/settings/releaseReadiness.test.ts apps/desktop/src/features/settings/SettingsPanel.tsx apps/desktop/src/features/settings/SettingsPanel.test.tsx package.json README.md tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "feat: 添加 Phase 19 发布就绪历史快照"
```

Expected: commit succeeds.

- [ ] **Step 4: Commit final status handoff**

If implementation and status are split, refresh status docs again and commit:

```bash
git add tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "docs: 记录 Phase 19 发布就绪历史快照状态"
```

Expected: final status commit succeeds and `git log -1 --oneline` returns the newest status checkpoint.

## Self-Review Checklist for Implementers

- [ ] Phase 19 starts from Red frontend tests and Red pytest before implementation.
- [ ] History snapshot contains sanitized metadata only.
- [ ] Settings renders history as read-only text with no gate-running action.
- [ ] Phase 19 verifier calls Phase 18 but Phase 18 does not require Phase 19.
- [ ] No logs ingestion, `local-guarded` mutation, dangerous command execution, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, or runtime capability is enabled.
