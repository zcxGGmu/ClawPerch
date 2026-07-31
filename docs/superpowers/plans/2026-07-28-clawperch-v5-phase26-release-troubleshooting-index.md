# ClawPerch V5 Phase 26 Release Troubleshooting Index Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a sanitized static release troubleshooting index and render it in Settings without enabling runtime/source/command/scanner/retention/export/archive behavior.

**Architecture:** Keep the existing safety-gate index, history, review checklist, boundary matrix, handoff packet, risk register, decision summary, operator runbook, release notes, and QA checklist as checked-in sources. Add a checked-in troubleshooting index JSON, extend the existing offline generator with an optional troubleshooting mode after runbook, render read-only troubleshooting rows in Settings, and add a Phase 26 verifier that calls the upstream Phase 25 gate while preventing circular dependencies.

**Tech Stack:** JSON release metadata, Python generator/verifier and pytest, React/TypeScript Settings metadata, Vitest/React Testing Library, pnpm workspace scripts, Markdown status docs.

---

## Files

- Create: `docs/architecture/adr-0023-release-troubleshooting-index.md`
- Create: `docs/superpowers/specs/2026-07-28-clawperch-v5-release-troubleshooting-index-design.md`
- Create: `docs/superpowers/plans/2026-07-28-clawperch-v5-phase26-release-troubleshooting-index.md`
- Create: `docs/release/clawperch-v5-release-troubleshooting-index.json`
- Create: `scripts/verify_phase26_release_troubleshooting_index.py`
- Create: `scripts/tests/test_phase26_release_troubleshooting_index.py`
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
- Create: `docs/architecture/adr-0023-release-troubleshooting-index.md`
- Create: `docs/superpowers/specs/2026-07-28-clawperch-v5-release-troubleshooting-index-design.md`
- Create: `docs/superpowers/plans/2026-07-28-clawperch-v5-phase26-release-troubleshooting-index.md`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.test.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.test.tsx`
- Create: `scripts/tests/test_phase26_release_troubleshooting_index.py`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`

- [ ] **Step 1: Add the Red metadata test**

Add assertions that `releaseReadiness.troubleshootingSchemaVersion` equals `clawperch.release-troubleshooting-index.v1`, `troubleshootingCountLabel` equals `排障索引 6 项`, and `troubleshootingItems` use the exact ordered ids:

```typescript
[
  "gate-chain-failure",
  "metadata-drift-failure",
  "sensitive-boundary-failure",
  "handoff-freshness-failure",
  "release-candidate-smoke-failure",
  "operator-sequence-gap",
]
```

- [ ] **Step 2: Add the Red SettingsPanel test**

Add assertions that Settings renders `发布排障索引`, `排障索引 6 项`, `Gate chain failure`, `Operator sequence gap`, and does not render `导出排障索引` or `运行排障门禁` buttons.

- [ ] **Step 3: Add the Red pytest**

```python
from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VERIFIER = ROOT / "scripts" / "verify_phase26_release_troubleshooting_index.py"


def test_phase26_release_troubleshooting_index_runs() -> None:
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
python3 -m pytest scripts/tests/test_phase26_release_troubleshooting_index.py -q
```

Expected: frontend tests fail because troubleshooting metadata/UI are missing; pytest fails because the Phase 26 verifier does not exist.

- [ ] **Step 5: Run planning checks**

Run:

```bash
python3 - <<'PY'
from pathlib import Path
paths = [
    Path("docs/architecture/adr-0023-release-troubleshooting-index.md"),
    Path("docs/superpowers/specs/2026-07-28-clawperch-v5-release-troubleshooting-index-design.md"),
    Path("docs/superpowers/plans/2026-07-28-clawperch-v5-phase26-release-troubleshooting-index.md"),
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
git add docs/architecture/adr-0023-release-troubleshooting-index.md docs/superpowers/specs/2026-07-28-clawperch-v5-release-troubleshooting-index-design.md docs/superpowers/plans/2026-07-28-clawperch-v5-phase26-release-troubleshooting-index.md apps/desktop/src/features/settings/releaseReadiness.test.ts apps/desktop/src/features/settings/SettingsPanel.test.tsx scripts/tests/test_phase26_release_troubleshooting_index.py tasks/todo.md tasks/clawperch-v5-development-checklist.md
git commit -m "docs: 规划 Phase 26 发布排障索引"
```

Expected: commit succeeds and intentionally leaves Phase 26 Red tests failing until implementation starts.

### Task 2: Troubleshooting Metadata Implementation

**Files:**
- Create: `docs/release/clawperch-v5-release-troubleshooting-index.json`
- Modify: `scripts/generate_phase18_release_readiness_metadata.py`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx`

- [ ] **Step 1: Add the sanitized troubleshooting JSON**

Create six ordered troubleshooting items with ids `gate-chain-failure`, `metadata-drift-failure`, `sensitive-boundary-failure`, `handoff-freshness-failure`, `release-candidate-smoke-failure`, and `operator-sequence-gap`. Use sanitized text and `pnpm verify:*` labels only.

- [ ] **Step 2: Extend the offline generator**

Add `--include-troubleshooting`. It requires `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook`, reads the troubleshooting JSON, validates schema/order/symptoms/safe checks/recovery hints/evidence commands/blocked scopes/redaction flags, and renders troubleshooting fields into `releaseReadiness.ts`.

- [ ] **Step 3: Render read-only Settings troubleshooting**

Add an inert `发布排障索引` section under the existing release-readiness panel. Render labels, symptom text, safe check text, recovery hint text, and evidence command labels as text only.

- [ ] **Step 4: Run focused Green frontend tests**

Run:

```bash
python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting
pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel
```

Expected: both frontend tests pass.

### Task 3: Phase 26 Verifier and Documentation

**Files:**
- Create: `scripts/verify_phase26_release_troubleshooting_index.py`
- Modify: `package.json`
- Modify: `README.md`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Add the root package script**

Add:

```json
"verify:phase26-release-troubleshooting-index-gate": "python3 scripts/verify_phase26_release_troubleshooting_index.py"
```

- [ ] **Step 2: Implement the Phase 26 verifier**

The verifier checks required files, troubleshooting schema, item order, symptom/safe-check/recovery text, evidence command labels, blocked scopes, redaction flags, generated metadata sync, Settings inertness, README/status docs, Phase 25 upstream gate, no Phase 18/19/20/21/22/23/24/25 circular dependency, Phase 25 generator independence, and `git diff --check`.

- [ ] **Step 3: Document Phase 26 in README**

Add a `### Phase 26 Release Troubleshooting Index` section with the root gate command and blocked-scope summary.

- [ ] **Step 4: Update status docs**

Record planning/Red checkpoint, implementation scope, Red evidence, Green evidence, unchanged blocked scopes, and next-startup prompt.

- [ ] **Step 5: Run Green Phase 26 verification**

Run:

```bash
python3 -m pytest scripts/tests/test_phase26_release_troubleshooting_index.py -q
pnpm verify:phase26-release-troubleshooting-index-gate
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
python3 -m pytest scripts/tests/test_phase26_release_troubleshooting_index.py -q
pnpm verify:phase26-release-troubleshooting-index-gate
pnpm verify:phase13-ci-safety-refresh-gate
pnpm verify:phase12-safety-manifest-gate
pnpm verify:phase11-age-retention-gate
pnpm verify:phase10-ci-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
pnpm --filter @clawperch/desktop typecheck
python3 -m py_compile scripts/generate_phase18_release_readiness_metadata.py scripts/verify_phase26_release_troubleshooting_index.py
pnpm verify:sensitive
git diff --check
```

Expected: all commands pass. The Phase 26 gate also runs Phase 25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.

- [ ] **Step 2: Review the diff for boundary drift**

Inspect the diff for Tauri command additions, source reads, Command Broker changes, scanner expansion, retention changes, raw output/payload retention, CI artifact upload, export/archive behavior, or non-inert Settings actions.

- [ ] **Step 3: Commit implementation checkpoint**

Run:

```bash
git add docs/release/clawperch-v5-release-troubleshooting-index.json scripts/generate_phase18_release_readiness_metadata.py apps/desktop/src/features/settings/releaseReadiness.ts apps/desktop/src/features/settings/SettingsPanel.tsx scripts/verify_phase26_release_troubleshooting_index.py package.json README.md tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "feat: 添加 Phase 26 发布排障索引"
```

Expected: commit succeeds after the full Phase 26 verification chain passes.

## Self-Review Checklist for Implementers

- [ ] ADR/spec/plan name Phase 26 consistently and contain no placeholder tokens.
- [ ] Red tests fail for missing generated troubleshooting fields, missing Settings UI, and missing verifier.
- [ ] Troubleshooting JSON stores sanitized operator metadata only.
- [ ] Generator requires runbook metadata before troubleshooting metadata and keeps earlier include modes independent.
- [ ] Settings renders text only and adds no buttons, IPC, file reads, shell execution, export, archive, upload, retention, or gate-running behavior.
- [ ] Phase 26 verifier calls the upstream Phase 25 gate and proves Phase 18-25 gates do not depend on Phase 26.
- [ ] Final verification includes focused tests, Phase 26 gate, explicit upstream gates, desktop typecheck, Python compile, sensitive scan, and `git diff --check`.
