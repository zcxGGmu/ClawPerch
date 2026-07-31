# ClawPerch V5 Phase 34 Release Evidence Gate Dependency Map Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a sanitized static release evidence gate dependency map and render it in Settings without enabling runtime/source/command/scanner/retention/export/archive/external-link/local-file-open, review-state, drill-progress, dependency-state, or gate-running behavior.

**Architecture:** Keep the existing release readiness JSON files as checked-in sources. Add a checked-in gate dependency map JSON, extend the existing offline generator with an optional evidence-gate-dependency-map mode after the drill script, render read-only dependency rows in Settings, and add a Phase 34 verifier that calls the upstream Phase 33 gate while preventing circular dependencies.

**Tech Stack:** Python 3 stdlib, TypeScript, React Testing Library/Vitest, pnpm package scripts, Markdown planning/status docs.

---

## File Structure

- Create: `docs/architecture/adr-0031-release-evidence-gate-dependency-map.md`
- Create: `docs/superpowers/specs/2026-07-30-clawperch-v5-release-evidence-gate-dependency-map-design.md`
- Create: `docs/superpowers/plans/2026-07-30-clawperch-v5-phase34-release-evidence-gate-dependency-map.md`
- Create: `docs/release/clawperch-v5-release-evidence-gate-dependency-map.json`
- Create: `scripts/verify_phase34_release_evidence_gate_dependency_map.py`
- Create: `scripts/tests/test_phase34_release_evidence_gate_dependency_map.py`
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

## Guardrails

- Do not add Tauri commands, IPC calls, provider reads, scanner access, Command Broker behavior, or retention behavior.
- Do not add Settings actions that run gates, create reports, export dependency maps, open links, open local files, or record dependency state.
- Do not add exports, archives, uploads, external links, local file-open behavior, localStorage/sessionStorage, review-state persistence, drill-progress persistence, or dependency-state persistence.
- Keep Phase 18 through Phase 33 generator and gate checks independent from optional Phase 34 metadata.
- Run Phase 34 pytest and the Phase 34 package gate serially because the verifier will temporarily rename the dependency map JSON while proving Phase 33 independence.

### Task 1: Planning and Red Tests

**Files:**
- Create: `docs/architecture/adr-0031-release-evidence-gate-dependency-map.md`
- Create: `docs/superpowers/specs/2026-07-30-clawperch-v5-release-evidence-gate-dependency-map-design.md`
- Create: `docs/superpowers/plans/2026-07-30-clawperch-v5-phase34-release-evidence-gate-dependency-map.md`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.test.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.test.tsx`
- Create: `scripts/tests/test_phase34_release_evidence_gate_dependency_map.py`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`

- [ ] **Step 1: Write ADR, spec, and implementation plan**

Document the static gate dependency map scope, rejected clickable graph/gate-runner alternatives, blocked capabilities, exact metadata contract, Settings inertness, Red tests, and final verification chain.

- [ ] **Step 2: Add releaseReadiness Red assertions**

Add assertions that `releaseReadiness.gateDependencyMapSchemaVersion` equals `clawperch.release-evidence-gate-dependency-map.v1`, `gateDependencyMapCountLabel` equals `门禁依赖 6 项`, and `gateDependencyMapItems` use the exact ordered ids:

```ts
[
  "runtime-gate-dependency",
  "scanner-gate-dependency",
  "command-gate-dependency",
  "privacy-gate-dependency",
  "artifact-gate-dependency",
  "handoff-gate-dependency",
]
```

- [ ] **Step 3: Add SettingsPanel Red assertions**

Add assertions that Settings renders `发布证据门禁依赖图`, `门禁依赖 6 项`, `Runtime gate dependency`, `Privacy gate dependency`, and does not render `导出依赖图`, `运行依赖门禁`, or `记录依赖状态` buttons.

- [ ] **Step 4: Add pytest wrapper for the future Phase 34 verifier**

```python
from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VERIFIER = ROOT / "scripts" / "verify_phase34_release_evidence_gate_dependency_map.py"


def test_phase34_release_evidence_gate_dependency_map_runs() -> None:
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

- [ ] **Step 5: Run Red tests and confirm expected failure**

Run:

```bash
pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel
python3 -m pytest scripts/tests/test_phase34_release_evidence_gate_dependency_map.py -q
```

Expected: frontend tests fail because dependency map metadata/UI are missing; pytest fails because the Phase 34 verifier does not exist.

- [ ] **Step 6: Commit planning and Red checkpoint**

```bash
git add docs/architecture/adr-0031-release-evidence-gate-dependency-map.md docs/superpowers/specs/2026-07-30-clawperch-v5-release-evidence-gate-dependency-map-design.md docs/superpowers/plans/2026-07-30-clawperch-v5-phase34-release-evidence-gate-dependency-map.md apps/desktop/src/features/settings/releaseReadiness.test.ts apps/desktop/src/features/settings/SettingsPanel.test.tsx scripts/tests/test_phase34_release_evidence_gate_dependency_map.py tasks/todo.md tasks/clawperch-v5-development-checklist.md
git commit -m "docs: 规划 Phase 34 发布证据门禁依赖图"
```

Expected: commit succeeds and intentionally leaves Phase 34 Red tests failing until implementation starts.

### Task 2: Static Dependency Metadata and Settings Rendering

**Files:**
- Create: `docs/release/clawperch-v5-release-evidence-gate-dependency-map.json`
- Modify: `scripts/generate_phase18_release_readiness_metadata.py`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx`

- [ ] **Step 1: Add the sanitized dependency map JSON**

Create six ordered dependency map items with ids `runtime-gate-dependency`, `scanner-gate-dependency`, `command-gate-dependency`, `privacy-gate-dependency`, `artifact-gate-dependency`, and `handoff-gate-dependency`. Use sanitized dependency checks, isolation boundaries, drill script item ids, gate order numbers, one primary `pnpm verify:*` command label, and upstream `pnpm verify:*` command labels only.

- [ ] **Step 2: Extend the offline metadata generator**

Add `--include-evidence-gate-dependency-map`. It requires `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --include-evidence-drill-script`, reads the dependency map JSON, validates schema/order/labels/drill references/gate order/gate commands/blocked scopes/redaction flags, and renders dependency map fields into `releaseReadiness.ts`.

- [ ] **Step 3: Render read-only Settings dependency map**

Add an inert `发布证据门禁依赖图` section under the existing release-readiness panel. Render labels, drill script item ids, gate order, primary gate command, upstream gate command labels, dependency-check text, and isolation-boundary text as text only.

- [ ] **Step 4: Regenerate metadata**

Run:

```bash
python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist --include-evidence-review-sequence --include-evidence-escalation-matrix --include-evidence-drill-script --include-evidence-gate-dependency-map
```

Expected: `releaseReadiness.ts` includes Phase 34 source comments, interfaces, count labels, and six dependency rows.

### Task 3: Phase 34 Verifier and Documentation

**Files:**
- Create: `scripts/verify_phase34_release_evidence_gate_dependency_map.py`
- Modify: `package.json`
- Modify: `README.md`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Add package script**

Add:

```json
"verify:phase34-release-evidence-gate-dependency-map-gate": "python3 scripts/verify_phase34_release_evidence_gate_dependency_map.py"
```

- [ ] **Step 2: Implement the Phase 34 verifier**

The verifier checks required files, dependency map schema, item order, numeric gate order, drill script item references, primary gate labels, upstream gate labels, blocked scopes, redaction flags, generated metadata sync, Settings inertness, README/status docs, Phase 33 upstream gate, no Phase 18/19/20/21/22/23/24/25/26/27/28/29/30/31/32/33 circular dependency, Phase 33 generator independence, and `git diff --check`.

- [ ] **Step 3: Document Phase 34 in README**

Add a `### Phase 34 Release Evidence Gate Dependency Map` section with the root gate command and blocked-scope summary.

- [ ] **Step 4: Update handoff docs**

Record planning/Red checkpoint, implementation scope, Red evidence, Green evidence, unchanged blocked scopes, serial gate note, and next-startup prompt.

- [ ] **Step 5: Run Green Phase 34 verification**

Run serially:

```bash
pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel
python3 -m pytest scripts/tests/test_phase34_release_evidence_gate_dependency_map.py -q
pnpm verify:phase34-release-evidence-gate-dependency-map-gate
```

Expected: all pass. The Phase 34 gate calls upstream Phase 33.

### Task 4: Final Verification and Checkpoint

**Files:**
- All files modified in Tasks 1-3.

- [ ] **Step 1: Run final verification chain**

Run serially:

```bash
python3 -m pytest scripts/tests/test_phase34_release_evidence_gate_dependency_map.py -q
pnpm verify:phase34-release-evidence-gate-dependency-map-gate
pnpm verify:phase13-ci-safety-refresh-gate
pnpm verify:phase12-safety-manifest-gate
pnpm verify:phase11-age-retention-gate
pnpm verify:phase10-ci-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
pnpm --filter @clawperch/desktop typecheck
python3 -m py_compile scripts/generate_phase18_release_readiness_metadata.py scripts/verify_phase34_release_evidence_gate_dependency_map.py
pnpm verify:sensitive
git diff --check
```

Expected: all commands pass. The Phase 34 gate also runs Phase 33/32/31/30/29/28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.

- [ ] **Step 2: Inspect boundary diff**

Inspect the diff for Tauri command additions, source reads, Command Broker changes, scanner expansion, retention changes, raw output/payload retention, CI artifact upload, export/archive behavior, external-link behavior, local file-open behavior, review-state persistence, drill-progress persistence, dependency-state persistence, or non-inert Settings actions.

- [ ] **Step 3: Commit implementation checkpoint**

```bash
git add docs/release/clawperch-v5-release-evidence-gate-dependency-map.json scripts/generate_phase18_release_readiness_metadata.py apps/desktop/src/features/settings/releaseReadiness.ts apps/desktop/src/features/settings/SettingsPanel.tsx scripts/verify_phase34_release_evidence_gate_dependency_map.py package.json README.md tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "feat: 添加 Phase 34 发布证据门禁依赖图"
```

Expected: commit succeeds after verification.

## Exit Criteria

- [ ] ADR 0031, Phase 34 spec, and Phase 34 plan exist and contain no unresolved drafting markers.
- [ ] Red tests fail for the expected missing dependency map metadata/UI/verifier reasons before implementation.
- [ ] `docs/release/clawperch-v5-release-evidence-gate-dependency-map.json` contains sanitized dependency rows only.
- [ ] Generated Settings metadata and Settings UI render `发布证据门禁依赖图` as read-only text.
- [ ] `pnpm verify:phase34-release-evidence-gate-dependency-map-gate` passes and calls the upstream Phase 33 gate.
- [ ] Phase 34 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local-file-open behavior, review-state persistence, drill-progress persistence, dependency-state persistence, or any runtime capability.
