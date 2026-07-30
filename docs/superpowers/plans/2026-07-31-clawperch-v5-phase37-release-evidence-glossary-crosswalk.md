# ClawPerch V5 Phase 37 Release Evidence Glossary Crosswalk Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a sanitized static release evidence glossary crosswalk and render it in Settings without enabling runtime/source/command/scanner/retention/export/archive/external-link/local-file-open, FAQ-state, review-state, drill-progress, dependency-state, failure-state, or gate-running behavior.

**Architecture:** Keep the existing release readiness JSON files as checked-in sources. Add a checked-in glossary crosswalk JSON after the Phase 28 evidence catalog, extend the existing offline generator with an optional evidence-glossary-crosswalk mode, render read-only crosswalk rows in Settings, and add a Phase 37 verifier that calls the upstream Phase 28 gate while preventing Phase 18-36 circular dependencies.

**Tech Stack:** Python 3 stdlib, TypeScript, React Testing Library/Vitest, pnpm package scripts, Markdown planning/status docs.

---

## File Structure

- Create: `docs/architecture/adr-0034-release-evidence-glossary-crosswalk.md`
- Create: `docs/superpowers/specs/2026-07-31-clawperch-v5-release-evidence-glossary-crosswalk-design.md`
- Create: `docs/superpowers/plans/2026-07-31-clawperch-v5-phase37-release-evidence-glossary-crosswalk.md`
- Create: `docs/release/clawperch-v5-release-evidence-glossary-crosswalk.json`
- Create: `scripts/verify_phase37_release_evidence_glossary_crosswalk.py`
- Create: `scripts/tests/test_phase37_release_evidence_glossary_crosswalk.py`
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
- Do not add Settings actions that run gates, create reports, export crosswalk content, open links, open local files, or record FAQ/review/failure/dependency/drill state.
- Do not add exports, archives, uploads, external links, local file-open behavior, localStorage/sessionStorage, FAQ-state persistence, review-state persistence, drill-progress persistence, dependency-state persistence, failure-state persistence, or raw command output retention.
- Keep Phase 18 through Phase 28 generator and gate checks independent from optional Phase 37 metadata.
- Keep Phase 29 through Phase 36 generator and gate checks independent from optional Phase 37 metadata.
- Run Phase 37 pytest and the Phase 37 package gate serially because the verifier will temporarily rename the crosswalk JSON while proving Phase 28 independence.

### Task 1: Planning and Red Tests

**Files:**
- Create: `docs/architecture/adr-0034-release-evidence-glossary-crosswalk.md`
- Create: `docs/superpowers/specs/2026-07-31-clawperch-v5-release-evidence-glossary-crosswalk-design.md`
- Create: `docs/superpowers/plans/2026-07-31-clawperch-v5-phase37-release-evidence-glossary-crosswalk.md`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.test.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.test.tsx`
- Create: `scripts/tests/test_phase37_release_evidence_glossary_crosswalk.py`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`

- [ ] **Step 1: Write ADR, spec, and implementation plan**

Document the static glossary crosswalk scope, rejected clickable action/state alternatives, blocked capabilities, exact metadata contract, Settings inertness, Red tests, and final verification chain.

- [ ] **Step 2: Add releaseReadiness Red assertions**

Add assertions that `releaseReadiness.evidenceGlossaryCrosswalkSchemaVersion` equals `clawperch.release-evidence-glossary-crosswalk.v1`, `evidenceGlossaryCrosswalkCountLabel` equals `术语交叉索引 6 项`, and `evidenceGlossaryCrosswalkItems` use the exact ordered ids:

```ts
[
  "runtime-term-crosswalk",
  "scanner-term-crosswalk",
  "command-term-crosswalk",
  "privacy-term-crosswalk",
  "metadata-term-crosswalk",
  "handoff-term-crosswalk",
]
```

- [ ] **Step 3: Add SettingsPanel Red assertions**

Add assertions that Settings renders `发布证据术语交叉索引`, `术语交叉索引 6 项`, `Runtime evidence term crosswalk`, `Privacy evidence term crosswalk`, and does not render `导出术语交叉索引`, `运行术语交叉索引门禁`, or `记录术语交叉索引状态` buttons.

- [ ] **Step 4: Add pytest wrapper for the future Phase 37 verifier**

```python
from __future__ import annotations

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VERIFIER = ROOT / "scripts" / "verify_phase37_release_evidence_glossary_crosswalk.py"


def test_phase37_release_evidence_glossary_crosswalk_runs() -> None:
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
python3 -m pytest scripts/tests/test_phase37_release_evidence_glossary_crosswalk.py -q
```

Expected: frontend tests fail because glossary crosswalk metadata/UI are missing; pytest fails because the Phase 37 verifier does not exist.

- [ ] **Step 6: Commit planning and Red checkpoint**

```bash
git add docs/architecture/adr-0034-release-evidence-glossary-crosswalk.md docs/superpowers/specs/2026-07-31-clawperch-v5-release-evidence-glossary-crosswalk-design.md docs/superpowers/plans/2026-07-31-clawperch-v5-phase37-release-evidence-glossary-crosswalk.md apps/desktop/src/features/settings/releaseReadiness.test.ts apps/desktop/src/features/settings/SettingsPanel.test.tsx scripts/tests/test_phase37_release_evidence_glossary_crosswalk.py tasks/todo.md tasks/clawperch-v5-development-checklist.md
git commit -m "docs: 规划 Phase 37 发布证据术语交叉索引"
```

Expected: commit succeeds and intentionally leaves Phase 37 Red tests failing until implementation starts.

### Task 2: Static Crosswalk Metadata and Settings Rendering

**Files:**
- Create: `docs/release/clawperch-v5-release-evidence-glossary-crosswalk.json`
- Modify: `scripts/generate_phase18_release_readiness_metadata.py`
- Modify: `apps/desktop/src/features/settings/releaseReadiness.ts`
- Modify: `apps/desktop/src/features/settings/SettingsPanel.tsx`

- [ ] **Step 1: Add the sanitized crosswalk JSON**

Create six ordered crosswalk items with ids `runtime-term-crosswalk`, `scanner-term-crosswalk`, `command-term-crosswalk`, `privacy-term-crosswalk`, `metadata-term-crosswalk`, and `handoff-term-crosswalk`. Use sanitized glossary term ids, evidence catalog item ids, crosswalk order numbers, safe interpretations, evidence surfaces, blocked misreads, and `pnpm verify:*` command labels only.

- [ ] **Step 2: Extend the offline metadata generator**

Add `--include-evidence-glossary-crosswalk`. It requires `--include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog`, reads the crosswalk JSON, validates schema/order/labels/glossary references/evidence references/crosswalk order/evidence commands/blocked scopes/redaction flags, and renders crosswalk fields into `releaseReadiness.ts`.

- [ ] **Step 3: Render read-only Settings crosswalk**

Add an inert `发布证据术语交叉索引` section under the existing release-readiness panel. Render labels, glossary term ids, evidence catalog item ids, crosswalk order, safe interpretation, evidence surface, blocked misread, and evidence command labels as text only.

- [ ] **Step 4: Regenerate metadata**

Run:

```bash
python3 scripts/generate_phase18_release_readiness_metadata.py --include-history --include-review --include-boundary --include-handoff --include-risk --include-decision --include-runbook --include-troubleshooting --include-glossary --include-evidence-catalog --include-evidence-glossary-crosswalk
```

Expected: `releaseReadiness.ts` includes Phase 37 source comments, interfaces, count labels, and six crosswalk rows.

### Task 3: Phase 37 Verifier and Documentation

**Files:**
- Create: `scripts/verify_phase37_release_evidence_glossary_crosswalk.py`
- Modify: `package.json`
- Modify: `README.md`
- Modify: `tasks/todo.md`
- Modify: `tasks/clawperch-v5-development-checklist.md`
- Modify: `tasks/next-startup-prompt.md`

- [ ] **Step 1: Add package script**

Add:

```json
"verify:phase37-release-evidence-glossary-crosswalk-gate": "python3 scripts/verify_phase37_release_evidence_glossary_crosswalk.py"
```

- [ ] **Step 2: Implement the Phase 37 verifier**

The verifier checks required files, crosswalk schema, item order, numeric crosswalk order, glossary term references, evidence catalog item references, evidence command labels, blocked scopes, redaction flags, generated metadata sync, Settings inertness, README/status docs, Phase 28 upstream gate, no Phase 18-28 circular dependency, no Phase 29-36 circular dependency, Phase 28 generator independence, and `git diff --check`.

- [ ] **Step 3: Document Phase 37 in README**

Add a `### Phase 37 Release Evidence Glossary Crosswalk` section with the root gate command and blocked-scope summary.

- [ ] **Step 4: Update handoff docs**

Record planning/Red checkpoint, implementation scope, Red evidence, Green evidence, unchanged blocked scopes, serial gate note, and next-startup prompt.

- [ ] **Step 5: Run Green Phase 37 verification**

Run serially:

```bash
pnpm --filter @clawperch/desktop test -- --run releaseReadiness SettingsPanel
python3 -m pytest scripts/tests/test_phase37_release_evidence_glossary_crosswalk.py -q
pnpm verify:phase37-release-evidence-glossary-crosswalk-gate
```

Expected: all pass. The Phase 37 gate calls upstream Phase 28.

### Task 4: Final Verification and Checkpoint

**Files:**
- All files modified in Tasks 1-3.

- [ ] **Step 1: Run final verification chain**

Run serially:

```bash
python3 -m pytest scripts/tests/test_phase37_release_evidence_glossary_crosswalk.py -q
pnpm verify:phase37-release-evidence-glossary-crosswalk-gate
pnpm verify:phase13-ci-safety-refresh-gate
pnpm verify:phase12-safety-manifest-gate
pnpm verify:phase11-age-retention-gate
pnpm verify:phase10-ci-gate
pnpm verify:phase9-diagnostics-gate
pnpm verify:phase8-release-gate
pnpm --filter @clawperch/desktop typecheck
python3 -m py_compile scripts/generate_phase18_release_readiness_metadata.py scripts/verify_phase37_release_evidence_glossary_crosswalk.py
pnpm verify:sensitive
git diff --check
```

Expected: all commands pass. The Phase 37 gate also runs Phase 28/27/26/25/24/23/22/21/20/19/18/17/16/15/14 upstream gates.

- [ ] **Step 2: Inspect boundary diff**

Inspect the diff for Tauri command additions, source reads, Command Broker changes, scanner expansion, retention changes, raw output/payload retention, CI artifact upload, export/archive behavior, external-link behavior, local file-open behavior, FAQ-state persistence, review-state persistence, drill-progress persistence, dependency-state persistence, failure-state persistence, or non-inert Settings actions.

- [ ] **Step 3: Commit implementation checkpoint**

```bash
git add docs/release/clawperch-v5-release-evidence-glossary-crosswalk.json scripts/generate_phase18_release_readiness_metadata.py apps/desktop/src/features/settings/releaseReadiness.ts apps/desktop/src/features/settings/SettingsPanel.tsx scripts/verify_phase37_release_evidence_glossary_crosswalk.py package.json README.md tasks/todo.md tasks/clawperch-v5-development-checklist.md tasks/next-startup-prompt.md
git commit -m "feat: 添加 Phase 37 发布证据术语交叉索引"
```

Expected: commit succeeds after verification.

## Exit Criteria

- [ ] ADR 0034, Phase 37 spec, and Phase 37 plan exist and contain no unresolved drafting markers.
- [ ] Red tests fail for the expected missing crosswalk metadata/UI/verifier reasons before implementation.
- [ ] `docs/release/clawperch-v5-release-evidence-glossary-crosswalk.json` contains sanitized crosswalk rows only.
- [ ] Generated Settings metadata and Settings UI render `发布证据术语交叉索引` as read-only text.
- [ ] `pnpm verify:phase37-release-evidence-glossary-crosswalk-gate` passes and calls the upstream Phase 28 gate.
- [ ] Phase 37 does not enable logs ingestion, local-guarded mutations, dangerous commands, broad scanner access, new retention behavior, raw provider payload persistence, raw command output retention, CI artifact upload, export/archive behavior, external-link behavior, local-file-open behavior, FAQ-state persistence, review-state persistence, drill-progress persistence, dependency-state persistence, failure-state persistence, or any runtime capability.
