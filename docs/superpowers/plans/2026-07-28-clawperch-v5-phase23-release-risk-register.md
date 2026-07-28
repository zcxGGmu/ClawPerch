# ClawPerch V5 Phase 23 Release Risk Register Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a sanitized static release risk register and render it in Settings without enabling runtime/source/command/scanner/retention/export behavior.

**Architecture:** Keep the existing safety-gate index, history, review checklist, boundary matrix, handoff packet, release notes, and QA checklist as checked-in sources. Add a checked-in risk register JSON, extend the existing offline generator with an optional risk mode after handoff, render read-only risk rows in Settings, and add a Phase 23 verifier that calls the upstream Phase 22 gate while preventing circular dependencies.

**Tech Stack:** JSON release metadata, Python generator/verifier and pytest, React/TypeScript Settings metadata, Vitest/React Testing Library, pnpm workspace scripts, Markdown status docs.

---

## Files

- Create: `docs/architecture/adr-0020-release-risk-register.md`
- Create: `docs/superpowers/specs/2026-07-28-clawperch-v5-release-risk-register-design.md`
- Create: `docs/superpowers/plans/2026-07-28-clawperch-v5-phase23-release-risk-register.md`
- Create: `docs/release/clawperch-v5-release-risk-register.json`
- Create: `scripts/verify_phase23_release_risk_register.py`
- Create: `scripts/tests/test_phase23_release_risk_register.py`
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
- Create: `docs/architecture/adr-0020-release-risk-register.md`
- Create: `docs/superpowers/specs/2026-07-28-clawperch-v5-release-risk-register-design.md`
- Create: `docs/superpowers/plans/2026-07-28-clawperch-v5-phase23-release-risk-register.md`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.test.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.test.tsx`
- Create: `scripts/tests/test_phase23_release_risk_register.py`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`

- [ ] **Step 1: Add the Red metadata test**

Add assertions that `releaseReadiness.riskSchemaVersion` equals `clawperch.release-risk-register.v1`, `riskCountLabel` equals `风险登记 6 项`, and `riskItems` use the exact ordered ids:

```typescript
[
  "fixture-mode-release-default",
  "local-scanner-scope",
  "command-boundary",
  "raw-payload-boundary",
  "release-metadata-drift",
  "export-artifact-boundary",
]
```

- [ ] **Step 2: Add the Red SettingsPanel test**

Add assertions that Settings renders `发布风险登记`, `风险登记 6 项`, `Fixture mode remains release default`, `Export/archive behavior remains blocked`, and does not render `导出风险登记` or `运行风险门禁` buttons.

- [ ] **Step 3: Add the Red pytest**

```python
from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VERIFIER = ROOT / "scripts" / "verify_phase23_release_risk_register.py"


def test_phase23_release_risk_register_runs() -> None:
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
python3 -m pytest scripts/tests/test_phase23_release_risk_register.py -q
```

Expected: frontend tests fail because risk metadata/UI are missing; pytest fails because the Phase 23 verifier does not exist.

- [ ] **Step 5: Run planning checks**

Run:

```bash
python3 - <<'PY'
from pathlib import Path
paths = [
    Path("docs/architecture/adr-0020-release-risk-register.md"),
    Path("docs/superpowers/specs/2026-07-28-clawperch-v5-release-risk-register-design.md"),
    Path("docs/superpowers/plans/2026-07-28-clawperch-v5-phase23-release-risk-register.md"),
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
git add docs/architecture/adr-0020-release-risk-register.md docs/superpowers/specs/2026-07-28-clawperch-v5-release-risk-register-design.md docs/superpowers/plans/2026-07-28-clawperch-v5-phase23-release-risk-register.md apps/desktop/src/features/settings/releaseReadiness.test.ts apps/desktop/src/features/settings/SettingsPanel.test.tsx scripts/tests/test_phase23_release_risk_register.py tasks/todo.md tasks/clawperch-v5-development-checklist.md
git commit -m "docs: 规划 Phase 23 发布风险登记"
```

Expected: commit succeeds and intentionally leaves Phase 23 Red tests failing until implementation starts.

### Task 2: Risk Register Metadata Implementation

**Files:**
- Create: `docs/release/clawperch-v5-release-risk-register.json`
- Modify: `scripts/generate_phase18_release_readiness_metadata.py`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx`

- [ ] **Step 1: Add the sanitized risk register JSON**

Create six ordered risk items with ids `fixture-mode-release-default`, `local-scanner-scope`, `command-boundary`, `raw-payload-boundary`, `release-metadata-drift`, and `export-artifact-boundary`. Use sanitized text and `pnpm verify:*` labels only.

- [ ] **Step 2: Extend the offline generator**

Add `--include-risk`. It requires `--include-history --include-review --include-boundary --include-handoff`, reads the risk register JSON, validates schema/order/severity/evidence commands/blocked scopes/redaction flags, and renders risk fields into `releaseReadiness.ts`.

- [ ] **Step 3: Render read-only Settings risk register**

Add an inert `发布风险登记` section under the existing release-readiness panel. Render labels, categories, severity labels, risk statements, mitigations, and evidence command labels as text only.

- [ ] **Step 4: Run focused Green frontend tests**

Run:

```bash
python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk
pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel
```

Expected: both frontend tests pass.

### Task 3: Phase 23 Verifier and Documentation

**Files:**
- Create: `scripts/verify_phase23_release_risk_register.py`
- Modify: `package.json`
- Modify: `README.md`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Add the root package script**

Add:

```json
"verify:phase23-release-risk-register-gate": "python3 scripts/verify_phase23_release_risk_register.py"
```

- [ ] **Step 2: Implement the Phase 23 verifier**

The verifier checks required files, risk schema, item order, severity labels, evidence command labels, blocked scopes, redaction flags, generated metadata sync, Settings inertness, README/status docs, Phase 22 upstream gate, no Phase 18/19/20/21/22 circular dependency, and `git diff --check`.

- [ ] **Step 3: Document Phase 23 in README**

Add a `### Phase 23 Release Risk Register` section with the root gate command and blocked-scope summary.

- [ ] **Step 4: Update status docs**

Record planning/Red checkpoint, implementation scope, Red evidence, Green evidence, unchanged blocked scopes, and next-startup prompt.

- [ ] **Step 5: Run Green Phase 23 verification**

Run:

```bash
python3 -m pytest scripts/tests/test_phase23_release_risk_register.py -q
pnpm verify:phase23-release-risk-register-gate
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
python3 -m pytest scripts/tests/test_phase23_release_risk_register.py -q
pnpm verify:phase23-release-risk-register-gate
pnpm verify:phase13-ci-safety-refresh-gate
pnpm verify:phase12-safety-manifest-gate
pnpm verify:phase11-age-retention-gate
pnpm verify:phase10-ci-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
pnpm --filter @clawperch/desktop typecheck
python3 -m py_compile scripts/generate_phase18_release_readiness_metadata.py scripts/verify_phase23_release_risk_register.py
pnpm verify:sensitive
git diff --check
```

Expected: all commands pass. The Phase 23 gate also runs Phase 22/21/20/19/18/17/16/15/14 upstream gates.

- [ ] **Step 2: Review the diff for boundary drift**

Inspect the diff for Tauri command additions, source reads, Command Broker changes, scanner expansion, retention changes, raw output/payload retention, CI artifact upload, export/archive behavior, or non-inert Settings actions.

- [ ] **Step 3: Commit implementation checkpoint**

Run:

```bash
git add docs/release/clawperch-v5-release-risk-register.json scripts/generate_phase18_release_readiness_metadata.py apps/desktop/src/features/settings/releaseReadiness.ts apps/desktop/src/features/settings/SettingsPanel.tsx scripts/verify_phase23_release_risk_register.py package.json README.md tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "feat: 添加 Phase 23 发布风险登记"
```

Expected: commit succeeds after the full Phase 23 verification chain passes.

- [ ] **Step 4: Commit final status handoff**

Run:

```bash
git add tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "docs: 记录 Phase 23 发布风险登记状态"
```

Expected: commit succeeds with completed scope, verification evidence, unchanged blocked scopes, and the next startup prompt.

## Self-Review Checklist for Implementers

- [ ] Phase 23 starts from Red SettingsPanel/releaseReadiness and pytest failures before implementation.
- [ ] Risk register is static metadata only.
- [ ] No Tauri command, frontend service, local source read, command execution, scanner, retention, export, archive, or CI artifact behavior changes.
- [ ] Phase 23 verifier calls Phase 22 but Phase 22 does not require Phase 23.
- [ ] README and handoff docs mention Phase 23 and blocked scopes.
- [ ] No raw command output, local paths, prompts, logs, scanner file contents, adapter stdout/stderr, full commands, or provider payloads are rendered or retained.
