# ClawPerch V5 Phase 22 Release Handoff Packet Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a sanitized static release handoff packet and render it in Settings without enabling runtime/source/command/scanner/retention/export behavior.

**Architecture:** Keep existing release notes, QA checklist, safety-gate index, history, review checklist, boundary matrix, and next-startup prompt as checked-in sources. Add a checked-in handoff packet JSON, extend the existing offline generator with an optional handoff mode, render read-only handoff rows in Settings, and add a Phase 22 verifier that calls the upstream Phase 21 gate while preventing circular dependencies.

**Tech Stack:** JSON release metadata, Python generator/verifier and pytest, React/TypeScript Settings metadata, Vitest/React Testing Library, pnpm workspace scripts, Markdown status docs.

---

## Files

- Create: `docs/architecture/adr-0019-release-handoff-packet.md`
- Create: `docs/superpowers/specs/2026-07-28-clawperch-v5-release-handoff-packet-design.md`
- Create: `docs/superpowers/plans/2026-07-28-clawperch-v5-phase22-release-handoff-packet.md`
- Create: `docs/release/clawperch-v5-release-handoff-packet.json`
- Create: `scripts/verify_phase22_release_handoff_packet.py`
- Create: `scripts/tests/test_phase22_release_handoff_packet.py`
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
- Create: `docs/architecture/adr-0019-release-handoff-packet.md`
- Create: `docs/superpowers/specs/2026-07-28-clawperch-v5-release-handoff-packet-design.md`
- Create: `docs/superpowers/plans/2026-07-28-clawperch-v5-phase22-release-handoff-packet.md`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.test.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.test.tsx`
- Create: `scripts/tests/test_phase22_release_handoff_packet.py`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`

- [ ] **Step 1: Add the Red metadata test**

Add assertions that `releaseReadiness.handoffSchemaVersion` equals `clawperch.release-handoff-packet.v1`, `handoffCountLabel` equals `交接包 7 项`, and `handoffItems` use the exact ordered ids:

```typescript
[
  "release-notes",
  "manual-qa-checklist",
  "safety-gate-index",
  "release-history",
  "release-review-checklist",
  "boundary-matrix",
  "startup-handoff",
]
```

- [ ] **Step 2: Add the Red SettingsPanel test**

Add assertions that Settings renders `发布交接包`, `交接包 7 项`, `Release notes`, `Next startup prompt`, and does not render a `导出交接包` button.

- [ ] **Step 3: Add the Red pytest**

```python
from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VERIFIER = ROOT / "scripts" / "verify_phase22_release_handoff_packet.py"


def test_phase22_release_handoff_packet_runs() -> None:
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
python3 -m pytest scripts/tests/test_phase22_release_handoff_packet.py -q
```

Expected: frontend tests fail because handoff metadata/UI are missing; pytest fails because the Phase 22 verifier does not exist.

- [ ] **Step 5: Run planning checks**

Run:

```bash
python3 - <<'PY'
from pathlib import Path
paths = [
    Path("docs/architecture/adr-0019-release-handoff-packet.md"),
    Path("docs/superpowers/specs/2026-07-28-clawperch-v5-release-handoff-packet-design.md"),
    Path("docs/superpowers/plans/2026-07-28-clawperch-v5-phase22-release-handoff-packet.md"),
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
git add docs/architecture/adr-0019-release-handoff-packet.md docs/superpowers/specs/2026-07-28-clawperch-v5-release-handoff-packet-design.md docs/superpowers/plans/2026-07-28-clawperch-v5-phase22-release-handoff-packet.md apps/desktop/src/features/settings/releaseReadiness.test.ts apps/desktop/src/features/settings/SettingsPanel.test.tsx scripts/tests/test_phase22_release_handoff_packet.py tasks/todo.md tasks/clawperch-v5-development-checklist.md
git commit -m "docs: 规划 Phase 22 发布交接包"
```

Expected: commit succeeds and intentionally leaves Phase 22 Red tests failing until implementation starts.

### Task 2: Handoff Packet Metadata Implementation

**Files:**
- Create: `docs/release/clawperch-v5-release-handoff-packet.json`
- Modify: `scripts/generate_phase18_release_readiness_metadata.py`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx`

- [ ] **Step 1: Add the sanitized handoff packet JSON**

Create seven ordered handoff items with ids `release-notes`, `manual-qa-checklist`, `safety-gate-index`, `release-history`, `release-review-checklist`, `boundary-matrix`, and `startup-handoff`. Use repository-relative artifact paths and `pnpm verify:*` labels only.

- [ ] **Step 2: Extend the offline generator**

Add `--include-handoff`. It requires `--include-history --include-review --include-boundary`, reads the handoff packet JSON, validates schema/order/paths/blocked scopes/redaction flags, and renders handoff fields into `releaseReadiness.ts`.

- [ ] **Step 3: Render read-only Settings handoff packet**

Add an inert `发布交接包` section under the existing release-readiness panel. Render labels, artifact paths, review focus text, and evidence command labels as text only.

- [ ] **Step 4: Run focused Green frontend tests**

Run:

```bash
python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff
pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel
```

Expected: both frontend tests pass.

### Task 3: Phase 22 Verifier and Documentation

**Files:**
- Create: `scripts/verify_phase22_release_handoff_packet.py`
- Modify: `package.json`
- Modify: `README.md`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Add the root package script**

Add:

```json
"verify:phase22-release-handoff-packet-gate": "python3 scripts/verify_phase22_release_handoff_packet.py"
```

- [ ] **Step 2: Implement the Phase 22 verifier**

The verifier checks required files, handoff schema, item order, artifact paths, evidence command labels, blocked scopes, redaction flags, generated metadata sync, Settings inertness, README/status docs, Phase 21 upstream gate, no Phase 18/19/20/21 circular dependency, and `git diff --check`.

- [ ] **Step 3: Document Phase 22 in README**

Add a `### Phase 22 Release Handoff Packet` section with the root gate command and blocked-scope summary.

- [ ] **Step 4: Update status docs**

Record planning/Red checkpoint, implementation scope, Red evidence, Green evidence, unchanged blocked scopes, and next-startup prompt.

- [ ] **Step 5: Run Green Phase 22 verification**

Run:

```bash
python3 -m pytest scripts/tests/test_phase22_release_handoff_packet.py -q
pnpm verify:phase22-release-handoff-packet-gate
```

Expected: both pass.

### Task 4: Final Verification, Review, and Handoff

**Files:**
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Run final regression gates**

Run:

```bash
pnpm verify:phase22-release-handoff-packet-gate
pnpm verify:phase21-release-boundary-matrix-gate
pnpm verify:phase13-ci-safety-refresh-gate
pnpm verify:phase12-safety-manifest-gate
pnpm verify:phase11-age-retention-gate
pnpm verify:phase10-ci-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
pnpm --filter @clawperch/desktop typecheck
python3 -m py_compile scripts/generate_phase18_release_readiness_metadata.py scripts/verify_phase22_release_handoff_packet.py
pnpm verify:sensitive
git diff --check
```

Expected: every command exits 0.

- [ ] **Step 2: Commit implementation checkpoint**

Run:

```bash
git add docs/release/clawperch-v5-release-handoff-packet.json scripts/generate_phase18_release_readiness_metadata.py scripts/verify_phase22_release_handoff_packet.py apps/desktop/src/features/settings/releaseReadiness.ts apps/desktop/src/features/settings/SettingsPanel.tsx package.json README.md
git commit -m "feat: 添加 Phase 22 发布交接包"
```

Expected: commit succeeds after Green verification.

- [ ] **Step 3: Refresh handoff docs**

Update `tasks/todo.md`, `tasks/clawperch-v5-development-checklist.md`, and `tasks/next-startup-prompt.md` with completed scope, unfinished scope, verification evidence, latest commits, and the exact next startup prompt.

- [ ] **Step 4: Commit final status handoff**

Run:

```bash
git add tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "docs: 记录 Phase 22 发布交接包状态"
```

Expected: final status checkpoint succeeds after fresh verification.
